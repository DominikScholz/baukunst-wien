"""Additional Latin letters. Single accents share components and GPOS anchors."""
import string
from unicodedata import normalize
from drawing import *
from nonletters import ink, lighter

def extended(d):
    v,h=d.v,d.h
    add=lambda *a,**kw: ink(d,*a,**kw)
    shape=lambda k: align(d[k].outline,0,0)
    # Capital sharp S. The diagonal terminal returns into the lower bowl
    # without closing the space above the foot of the left stem.
    es=lighter(d,'M0 0 V436 C0 597 105 700 271 700 H560 V601 L428 425 C544 420 635 335 635 215 C635 93 542 0 411 0 H201 V103 H408 C478 103 526 149 526 215 C526 281 478 328 408 328 H268 V416 L407 597 H271 C171 597 110 537 110 436 V0 Z')
    add('ẞ',es,103,63,key='B')
    d.alias('germandbls',glyphname('ẞ'),char='ß')
    ea=shape('E')
    cross=rect(212,350,453,350+h)
    add('Æ',union(offset(ea,407),poly(0,0,d.pick(120,108),0,407,700,299,700),cross),18,80)
    oe=union(offset(ea,412),flipx(shape('D'),412+v))
    add('Œ',oe,60,78)
    oslash=union(shape('O'),poly(-13,-32,88,-32,718,732,617,732))
    add('Ø',oslash,46,46,key='O')
    add('Ð',union(shape('D'),rect(-86,338,242,338+h-10)),42,59,key='D')
    d.alias('Dcroat','Eth',char='Đ')
    hb=union(shape('H'),rect(-66,498,d['H'].bounds[2]-d['H'].bounds[0]+66,573))
    add('Ħ',hb,47,47)
    add('Ŧ',union(shape('T'),rect(93,297,width(shape('T'))-93,297+h-14)),24,24,key='T')
    add('Ł',union(shape('L'),poly(-87,253,289,430,289,539,-87,362)),43,38)
    add('Ŀ',group(shape('L'),ellipse(382,358,63)),104,27,key='L')
    thorn=lighter(d,'M0 0 V700 H110 V593 H351 C498 593 594 495 594 361 C594 227 498 129 351 129 H110 V0 Z M110 232 H345 C428 232 485 282 485 361 C485 440 428 490 345 490 H110 Z')
    add('Þ',thorn,106,65)
    ij=group(shape('I'),offset(shape('J'),v+132))
    add('Ĳ',ij,113,106)
    eng=union(shape('N'),path(f'M{width(shape("N"))} 19 V-8 C{width(shape("N"))} -164 521 -207 374 -207 V{-207+h} C470 {-207+h} {width(shape("N"))-v} -76 {width(shape("N"))-v} 8 V19 Z'))
    add('Ŋ',eng,106,106,key='N')
    add('ŉ',group(shape('quoteright'),offset(shape('N'),244)),45,106)
    for l in 'ÆŒØÐÞĐĦĲĿŁŊŦ':
        d.alias(glyphname(l.lower()),glyphname(l),char=l.lower())
    for ch,k in [('ı','I'),('ȷ','J'),('ĸ','K'),('ſ','S')]:
        d.alias(glyphname(ch),k,char=ch)
    mu=union(scale(shape('U'),.77,.76),rect(0,-176,round(v*.77),516),
             rect(round((width(shape('U'))-v)*.77),0,round(width(shape('U'))*.77),516))
    add('µ',mu,76)
    # Legacy precomposed forms. TT uses OpenType substitution.
    for ch,s in [('ﬀ','FF'),('ﬁ','FI'),('ﬂ','FL'),('ﬃ','FFI'),('ﬄ','FFL'),('ﬆ','ST')]:
        x=0
        parts=[]
        for c in s:
            parts.append(offset(d[c].outline,x))
            x+=d[c].advance-14
        d.add(glyphname(ch),group(*parts),advance=x+14,char=ch)

def marks(d):
    pick=d.pick
    ac=poly(-101,773,-2,773,160,912,16,912)
    dot=ellipse(0,840,pick(58,54))
    wide=pick(116,109)
    dia=group(offset(dot,-wide),offset(dot,wide))
    acute_pair=group(offset(scale(ac,.81,1),-107),offset(scale(ac,.81,1),91))
    circum=poly(-200,769,-61,910,61,910,200,769,85,769,0,850,-85,769)
    caron=flipy(circum,1679)
    wave=offset(scale(d['asciitilde'].outline,.78,.70),-260,591)
    breve=path('M-196 917 H-107 C-98 864 -59 842 0 842 C59 842 98 864 107 917 H196 C186 817 107 768 0 768 C-107 768 -186 817 -196 917 Z')
    ogonek=path('M-33 10 H49 C-14 -34 -44 -62 -44 -92 C-44 -116 -23 -129 4 -129 C29 -129 49 -122 71 -111 L89 -171 C59 -190 25 -200 -18 -200 C-85 -200 -131 -164 -131 -111 C-131 -65 -94 -23 -33 10 Z')
    cedilla=path('M-29 12 H50 L28 -44 C87 -45 115 -73 115 -117 C115 -174 63 -209 -13 -209 C-60 -209 -100 -200 -134 -180 L-107 -126 C-77 -142 -52 -148 -22 -148 C13 -148 33 -137 33 -118 C33 -101 15 -92 -14 -92 H-71 Z')
    comma=poly(-38,-51,87,-51,7,-206,-82,-206)
    markpaths={
        '\u0300':(flipx(ac,0),'`','top'),
        '\u0301':(ac,'´','top'),
        '\u0302':(circum,'ˆ','top'),
        '\u0303':(wave,'˜','top'),
        '\u0304':(rect(-173,796,173,878),'¯','top'),
        '\u0306':(breve,'˘','top'),
        '\u0307':(dot,'˙','top'),
        '\u0308':(dia,'¨','top'),
        '\u030a':(ring(0,853,102,pick(60,55)),'˚','top'),
        '\u030b':(acute_pair,'˝','top'),
        '\u030c':(caron,'ˇ','top'),
        '\u0323':(offset(dot,0,-967),'','bottom'),
        '\u0326':(comma,'','bottom'),
        '\u0327':(cedilla,'¸','bottom'),
        '\u0328':(ogonek,'˛','ogonek'),
        '\u0331':(rect(-173,-152,173,-70),'','bottom'),
    }
    # The origin of each combining mark is its own attachment anchor.
    for char,(p,spacing,tag) in markpaths.items():
        name=glyphname(char)
        d.add(name,p,advance=0,char=char)
        d.mark_types[name]=tag
        if spacing:
            ink(d,spacing,p,60)
    # A full-width tilde or diaeresis on two adjacent I's would collide.
    # Compact marks keep the stem and the original spacing of the I.
    narrow={}
    for char,factor in [('\u0300',.86),('\u0301',.86),('\u0302',.72),
                        ('\u0303',.66),('\u0304',.80),('\u0306',.72),
                        ('\u0308',.82),('\u030b',.66),('\u030c',.72),
                        ('\u0331',.80)]:
        n=glyphname(char)
        mark=n+'.narrow'
        p=scale(d[n].outline,factor,1)
        if char=='\u0308':
            rd=pick(53,50)
            p=group(ellipse(-88,840,rd),ellipse(88,840,rd))
        d.add(mark,p,advance=0)
        d.mark_types[mark]=d.mark_types[n]
        narrow[n]=mark
    # Slovak L has a compact shoulder mark beside its vertical. The
    # cap forms D and T have a broad, shallow caron above their tops.
    d.add('caron.side',poly(36,700,151,700,71,514,-4,514),advance=0)
    d.mark_types['caron.side']='side'
    d.add('caron.cap',poly(-201,903,-85,903,0,833,85,903,201,903,58,771,-58,771),advance=0)
    d.mark_types['caron.cap']='top'
    d.alias('uni02C9','macron',char='ˉ')
    d.alias('uni02BC','quoteright',char='ʼ')
    # Align to the cap or bowl, not to the total advance or the tail of a Q.
    for char in string.ascii_letters+'ÆæŒœØøÐðÞþßẞŁłıȷ':
        n=glyphname(char)
        g=d[n]
        key=g.key
        x=round(g.center)
        top=x+{'A':-5,'B':-38,'C':24,'D':-21,'E':-15,'F':-8,'G':-2,
               'J':61,'L':-90,'P':-20,'Q':-14,'R':-37,'S':-9,'Z':-8}.get(key,0)
        if char in 'Ææ':
            top=round(g.bounds[2]-width(d['E'].outline)/2-18)
        bottom=x+{'C':24,'G':-2,'J':0,'S':6,'T':0,'E':0,'L':0}.get(key,0)
        if key=='K':
            bottom=x-11
        if key in ['A','E','L']:
            og=round(g.bounds[2]-70)
        elif key=='U':
            og=x+75
        elif key=='O':
            og=x+72
        else:
            og=bottom
        d.anchors[n]={'top':top,'bottom':bottom,'ogonek':og}
        if key=='L':
            d.anchors[n]['side']=g.left+d.v+73
    # Single-accent Latin additions. Double-deck accents need their own
    # vertical space and aren't claimed as part of this display design.
    ranges=[range(0xc0,0x180),range(0x1cd,0x1dd),range(0x1de,0x1f6),
            range(0x1f8,0x200),range(0x218,0x21c),range(0x21e,0x220),
            range(0x226,0x234),range(0x1e00,0x1e96),range(0x1ea0,0x1efa)]
    for codes in ranges:
        for i in codes:
            if i in d.cmap:
                continue
            ch=chr(i)
            dec=normalize('NFD',ch)
            if len(dec)!=2 or dec[1] not in markpaths:
                continue
            base=glyphname(dec[0])
            mark=glyphname(dec[1])
            if base in ('I','i'):
                mark=narrow.get(mark,mark)
            if dec[1]=='\u030c' and dec[0].upper()=='L':
                mark='caron.side'
            if dec[1]=='\u030c' and dec[0].upper() in 'DT':
                mark='caron.cap'
            if dec[0].upper() in 'GKLNR' and dec[1]=='\u0327':
                mark=glyphname('\u0326')
            if base not in d.anchors:
                continue
            k=d.mark_types[mark]
            x=d.anchors[base][k]
            g=d[base]
            p=offset(d[mark].outline,x)
            if mark in (glyphname('\u0328'),glyphname('\u0327')):
                outline=union(g.outline,p)
                comp=()
            else:
                outline=group(g.outline,p)
                comp=((base,0,0),(mark,x,0))
            d.add(glyphname(ch),outline,advance=g.advance,char=ch,key=g.key,components=comp)

def draw(d):
    extended(d)
    marks(d)
