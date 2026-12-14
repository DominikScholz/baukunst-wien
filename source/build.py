"""Compile the hand-drawn outlines into OpenType, TrueType, and WOFF2 fonts."""
from pathlib import Path
from io import BytesIO
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.ttProgram import Program
from fontTools.misc.timeTools import timestampSinceEpoch
from fontTools.misc.roundTools import otRound
from drawing import *
import capitals
import string

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'Baukunst Wien'
FAMILY='Baukunst Wien'
VERSION='1.002'
DATE=timestampSinceEpoch(1797206400)
COPYRIGHT='Copyright 2026 Dominik Scholz'
LICENSE_URL='https://openfontlicense.org'
LICENSE=('This Font Software is licensed under the SIL Open Font License, Version 1.1. '
         'This license is available with a FAQ at: '+LICENSE_URL)

def start(light=False):
    d=Design(light)
    d.add('.notdef',union(cut(rect(0,0,500,700),rect(58,58,442,642)),
                          clip(bar(22,21,478,679,57),rect(0,0,500,700))),75)
    d.space('.null',0,0)
    d.space('nonmarkingreturn',13,305)
    d.space('space',32,d.pick(291,535))
    capitals.draw(d)
    for letter in string.ascii_lowercase:
        d.alias(letter,letter.upper())
    return d

def build_design(light=False):
    d=start(light)
    import nonletters, latin, layout
    nonletters.draw(d)
    latin.draw(d)
    layout.space(d)
    return d,layout.features(d)

def names(d):
    fullname=FAMILY+' '+d.style
    ps=fullname.replace(' ','-').replace('Baukunst-Wien','BaukunstWien')
    return {
        'copyright':COPYRIGHT,
        'familyName':fullname if d.light else FAMILY,
        'styleName':'Regular',
        'typographicFamily':FAMILY,
        'typographicSubfamily':d.style,
        'uniqueFontIdentifier':f'{VERSION};BWIE;{ps}',
        'fullName':fullname,
        'psName':ps,
        'version':'Version '+VERSION,
        'description':'Geometric display capitals drawn from the cover lettering of Die Baukunst unserer Zeit. Includes the original joined TT.',
        'sampleText':'Die Baukunst unserer Zeit',
        'licenseDescription':LICENSE,
        'licenseInfoURL':LICENSE_URL,
    }

def flatten(d,components,dx=0,dy=0):
    """Expand component aliases so no glyph depends on nested composites."""
    for name,x,y in components:
        child=d[name]
        if child.components:
            yield from flatten(d,child.components,dx+x,dy+y)
        else:
            yield name,dx+x,dy+y

def compile_font(d,features,ttf=True):
    fb=FontBuilder(1000,isTTF=ttf)
    font=fb.font
    font.recalcTimestamp=False
    fb.setupHead(fontRevision=float(VERSION),created=DATE,modified=DATE,lowestRecPPEM=8)
    fb.setupGlyphOrder(list(d.glyphs))
    fb.setupCharacterMap(d.cmap)
    metrics={name:(g.advance,otRound(g.bounds[0])) for name,g in d.glyphs.items()}
    nameset=names(d)
    if ttf:
        glyphs={}
        for name,g in d.glyphs.items():
            dest=TTGlyphPen(d.glyphs)
            if g.components:
                for base,x,y in flatten(d,g.components):
                    dest.addComponent(base,(1,0,0,1,x,y))
            else:
                g.outline.draw(Cu2QuPen(dest,.48,reverse_direction=True))
            glyphs[name]=dest.glyph(dropImpliedOnCurves=True)
        fb.setupGlyf(glyphs)
        for name,gg in glyphs.items():
            if hasattr(gg,'xMin'):
                metrics[name]=(d[name].advance,gg.xMin)
        # Keep thin diagonals intact in monochrome rasterizers.
        font['prep']=newTable('prep')
        font['prep'].program=Program()
        font['prep'].program.fromAssembly(['PUSHW[ ] 511','SCANCTRL[ ]','PUSHB[ ] 4','SCANTYPE[ ]'])
        font['gasp']=newTable('gasp')
        font['gasp'].version=1
        font['gasp'].gaspRange={65535:10}
    else:
        strings={}
        for name,g in d.glyphs.items():
            pen=T2CharStringPen(g.advance,None)
            g.outline.draw(pen)
            strings[name]=pen.getCharString()
        fb.setupCFF(nameset['psName'],dict(FullName=nameset['fullName'],FamilyName=FAMILY,
                    Weight=d.style,version=VERSION,UnderlinePosition=-120,UnderlineThickness=56),strings,
                    dict(BlueValues=[-8,0,700,708],StdHW=d.h,StdVW=d.v))
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=975,descent=-225,lineGap=0,caretSlopeRise=1)
    fb.setupNameTable(nameset,mac=False)
    fb.setupOS2(version=4,sTypoAscender=975,sTypoDescender=-225,sTypoLineGap=0,
                usWinAscent=975,usWinDescent=225,sCapHeight=700,sxHeight=700,
                usWeightClass=d.weight,usWidthClass=5,fsType=0,fsSelection=0xC0,
                achVendID='BWIE',usDefaultChar=0,usBreakChar=32,
                yStrikeoutSize=63,yStrikeoutPosition=370,
                ySubscriptXSize=615,ySubscriptYSize=615,ySubscriptXOffset=0,ySubscriptYOffset=135,
                ySuperscriptXSize=615,ySuperscriptYSize=615,ySuperscriptXOffset=0,ySuperscriptYOffset=334)
    font['OS/2'].recalcCodePageRanges(font)
    fb.setupPost(underlinePosition=-120,underlineThickness=56,keepGlyphNames=ttf)
    fb.setupMaxp()
    if ttf:
        font['maxp'].maxStackElements=1
    if features:
        addOpenTypeFeaturesFromString(font,features)
    return font

def emit(d,fea,out=OUT):
    stem=names(d)['psName']
    for folder in ('TrueType','OpenType','Web'):
        (out/folder).mkdir(exist_ok=True,parents=True)
    ttf=out/'TrueType'/(stem+'.ttf')
    compile_font(d,fea,True).save(ttf)
    compile_font(d,fea,False).save(out/'OpenType'/(stem+'.otf'))
    web=TTFont(ttf,recalcTimestamp=False)
    web.flavor='woff2'
    web.save(out/'Web'/(stem+'.woff2'))
    print(stem,len(d.cmap),'code points,',len(d.glyphs),'glyphs')

if __name__=='__main__':
    for light in [False,True]:
        emit(*build_design(light))
