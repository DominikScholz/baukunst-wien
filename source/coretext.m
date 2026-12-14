// Isolated, process-only Core Text validation. Does not install or persist fonts.
#import <Foundation/Foundation.h>
#import <CoreText/CoreText.h>
#include <stdio.h>
#include <stdlib.h>

static void check(BOOL condition, NSString *reason) {
    if (!condition) {
        fprintf(stderr,"%s\n",reason.UTF8String);
        exit(1);
    }
}
static void validateText(CTFontRef font, NSString *text, int expectedCount) {
    NSDictionary *attrs=@{(__bridge NSString*)kCTFontAttributeName: (__bridge id)font};
    NSAttributedString *line=[[NSAttributedString alloc] initWithString:text attributes:attrs];
    CTLineRef ct=CTLineCreateWithAttributedString((__bridge CFAttributedStringRef)line);
    CFIndex count=CTLineGetGlyphCount(ct);
    check(count==expectedCount,[NSString stringWithFormat:@"Unexpected glyph count on %@, got %ld, wanted %d",text,count,expectedCount]);
    double width=CTLineGetTypographicBounds(ct,NULL,NULL,NULL);
    NSString *expectedName=CFBridgingRelease(CTFontCopyPostScriptName(font));
    for (id obj in (__bridge NSArray *)CTLineGetGlyphRuns(ct)) {
        CTRunRef run=(__bridge CTRunRef)obj;
        CTFontRef used=CFDictionaryGetValue(CTRunGetAttributes(run),kCTFontAttributeName);
        NSString *usedName=CFBridgingRelease(CTFontCopyPostScriptName(used));
        check([usedName isEqualToString:expectedName], [NSString stringWithFormat:@"Unexpected fallback from %@ to %@",expectedName,usedName]);
        CGGlyph glyphs[CTRunGetGlyphCount(run)];
        CTRunGetGlyphs(run,CFRangeMake(0,0),glyphs);
        for (int i=0;i<CTRunGetGlyphCount(run);i++)
            check(glyphs[i]!=0,@"Missing glyph");
    }
    printf("    %-18s  %2ld glyphs   %7.1f units\n",text.UTF8String,count,width);
    CFRelease(ct);
}
int main(int argc, const char** argv) {
    @autoreleasepool {
        for(int i=1;i<argc;i++) {
            NSURL *url=[NSURL fileURLWithPath:[NSString stringWithUTF8String:argv[i]]];
            CFErrorRef err=nil;
            BOOL ok=CTFontManagerRegisterFontsForURL((__bridge CFURLRef)url,kCTFontManagerScopeProcess,&err);
            if(!ok) {
                if(err) CFShow(err);
                check(NO,@"Process registration failed");
            }
        }
        for(NSString *weight in @[@"Regular",@"Light"]) {
            NSString *expected=[@"BaukunstWien-" stringByAppendingString:weight];
            CTFontRef f=CTFontCreateWithName((__bridge CFStringRef)expected,1000,NULL);
            NSString *family=CFBridgingRelease(CTFontCopyFamilyName(f));
            NSString *style=CFBridgingRelease(CTFontCopyName(f,kCTFontStyleNameKey));
            NSString *ps=CFBridgingRelease(CTFontCopyPostScriptName(f));
            printf("%s / %s / %s / %ld glyphs\n",family.UTF8String,style.UTF8String,ps.UTF8String,CTFontGetGlyphCount(f));
            check([family isEqualToString:@"Baukunst Wien"],@"Wrong family name");
            check([style isEqualToString:weight],@"Wrong style");
            check([ps isEqualToString:expected],@"Wrong PostScript name");
            check(CTFontGetCapHeight(f)==700,@"Wrong cap height");
            validateText(f,@"DIE BAUKUNST",12);
            validateText(f,@"UNSERER ZEIT",12);
            validateText(f,@"OTTO WAGNER",10);
            validateText(f,@"Otto Wagner",10);
            validateText(f,@"ÄÖÜẞ äöüß",9);
            validateText(f,@"Straße № 24",11);
            validateText(f,@"0123456789",10);
            for (CGGlyph g=1;g<CTFontGetGlyphCount(f);g++) {
                CGPathRef path=CTFontCreatePathForGlyph(f,g,NULL);
                if(path) {
                    CGRect b=CGPathGetBoundingBox(path);
                    if(!CGRectIsNull(b)) check(CGRectGetWidth(b)<3000,@"Invalid glyph");
                    CGPathRelease(path);
                }
            }
            CFRelease(f);
        }
    }
}
