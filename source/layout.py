"""Spacing classes, pair kerning and OpenType layout for both cuts."""
from collections import defaultdict
from drawing import *

def space(d):
    k=d.kern
    def pairs(lefts,rights,n):
        for l in lefts:
            for r in rights:
                k[l,r]=n
    # Straight stems, open shapes, diagonals and bowls.
    stems='BDEFHIKLMNPRU'
    roundleft='CGOQ'
    pairs(stems,'VWY',-19)
    pairs('HKMNPRU','A',-14)
    pairs('IL','CGOQ',-7)
    pairs('B','AVWY',-25)
    pairs('B','T',-25)
    pairs('B','X',-9)
    pairs('C','CGOQ',-30)
    pairs('C','J',-13)
    pairs('D','ATVWXY',-51)
    pairs('D','J',-33)
    pairs('D','Z',-17)
    pairs('E','VWX',5)
    pairs('E','Y',3)
    pairs('E','J',11)
    pairs('E','T',5)
    pairs('F','J',-110)
    pairs('F','A',-130)
    pairs('F','CGOQ',-16)
    pairs('F','VWTY',32)
    pairs('F','X',12)
    pairs('F','Z',-9)
    pairs('HNMU','T',-12)
    pairs('HI','J',-10)
    pairs('I','AVWY',-18)
    pairs('J','A',-47)
    pairs('J','J',-21)
    pairs('K','CGOQ',-76)
    pairs('K','S',-17)
    pairs('K','J',7)
    pairs('K','A',35)
    pairs('K','VWY',32)
    pairs('K','T',15)
    pairs('K','X',27)
    pairs('L','CGOQ',-63)
    pairs('L','T',-177)
    pairs('L','VW',-124)
    pairs('L','Y',-156)
    pairs('L','U',-42)
    pairs('L','J',54)
    pairs('L','A',40)
    pairs('L','X',35)
    pairs('L','Z',27)
    pairs('O','A',-52)
    pairs('O','VW',-53)
    pairs('O','XY',-57)
    pairs('O','J',-38)
    pairs('O','Z',-30)
    pairs('OQ','CGOQ',-9)
    pairs('P','A',-117)
    pairs('P','J',-96)
    pairs('P','T',4)
    pairs('P','VWY',-6)
    pairs('P','X',-19)
    pairs('P','Z',-12)
    pairs('Q','A',16)
    pairs('Q','VWY',-51)
    pairs('Q','T',-34)
    pairs('R','CGOQ',-54)
    pairs('R','VW',-81)
    pairs('R','Y',-98)
    pairs('R','T',-66)
    pairs('R','U',-32)
    pairs('R','X',-10)
    pairs('R','A',-18)
    pairs('S','VWY',-41)
    pairs('S','A',-13)
    pairs('S','J',0)
    pairs('S','X',-14)
    pairs('S','Z',-9)
    pairs('T','A',-151)
    pairs('T','CGOQ',-42)
    pairs('T','J',-165)
    pairs('T','S',-18)
    pairs('T','TVWY',58)
    pairs('T','X',43)
    pairs('T','Z',18)
    pairs('T',stems,-10)
    pairs('U','J',-38)
    pairs('U','A',-51)
    pairs('A',stems,-19)
    pairs('A','A',63)
    pairs('A','CGOQ',-55)
    pairs('A','J',43)
    pairs('A','T',-154)
    pairs('A','VW',-118)
    pairs('A','Y',-125)
    pairs('A','X',51)
    pairs('A','Z',29)
    pairs('VYW',stems,-23)
    pairs('VW','A',-119)
    pairs('VW','CGOQ',-55)
    pairs('VW','J',-96)
    pairs('VW','S',-12)
    pairs('VYW','T',64)
    pairs('VYW','VWY',72)
    pairs('VYW','X',60)
    pairs('VYW','Z',31)
    pairs('X','A',45)
    pairs('X','CGOQ',-64)
    pairs('X','J',11)
    pairs('X','S',-10)
    pairs('X','T',45)
    pairs('X','VWY',58)
    pairs('X','X',44)
    pairs('X','Z',21)
    pairs('Y','A',-128)
    pairs('Y','CGOQ',-70)
    pairs('Y','J',-134)
    pairs('Y','S',-26)
    pairs('Z','CGOQ',-36)
    pairs('Z','J',15)
    pairs('Z','A',25)
    pairs('Z','T',12)
    pairs('Z','VWY',27)
    pairs('Z','X',18)
    # Pair targets, in units of ink-to-ink spacing, derived from the two
    # title lines and the more widely spaced byline. The glyphs themselves
    # remain unchanged for text having different neighboring characters.
    gaps=dict(DI=169,IE=245,BA=66,AU=67,UK=212,KU=83,UN=208,NS=182,ST=75,
              SE=158,ER=193,RE=223,ZE=166,EI=215,IT=115,OT=51,TO=51,WA=-56,
              AG=19,GN=151,NE=226)
    if d.light:
        gaps.update(ER=215,GN=143,NE=237,WA=-54,AG=18)
    for (a,b),target in gaps.items():
        k[a,b]=target-d[a].right-d[b].left
    # Translate letter groups across special and accented forms.
    for n,l,r in [('AE','A','E'),('OE','O','E'),('IJ','I','J'),('Thorn','N','P')]:
        for (a,b),value in list(k.items()):
            if b==l:
                k[a,n]=value
            if a==r:
                k[n,b]=value
    pairs(['Thorn'],'J',-62)
    stops=['period','comma','ellipsis','lowquote']
    quotes=['quotesingle','quotedbl','openquote','closequote']
    pairs('ATVWY',['hyphen'],-37)
    pairs('KX',['hyphen'],-60)
    pairs(['hyphen'],'ATVWY',-41)
    pairs(['hyphen'],'X',-60)
    pairs('A',quotes,-104)
    pairs(quotes,'A',-102)
    pairs('L',quotes,-124)
    pairs(quotes,'J',-111)
    pairs('DVWYOT',stops,-69)
    pairs('TFP',stops,-137)
    pairs('A',stops,23)
    pairs(stops,'TVWY',-109)
    pairs(stops,'A',25)
    pairs('VWTY',quotes,49)
    pairs(quotes,'TVWY',51)
    pairs(['slash'],'A',-81)
    pairs('WVY',['slash'],-80)
    pairs('LF',['parenleft'],-24)
    pairs(['parenleft'],'CGOQ',-25)
    pairs('DO',['parenright'],-25)
    pairs('A',['guillemotright'],13)
    pairs('A',['guillemotleft'],-47)
    pairs(['guillemotright'],'A',-47)
    pairs('TVYW',['guillemotleft'],-63)
    pairs(['guillemotright'],'TVWY',-63)
    pairs('VYTW',['colon','semicolon'],-31)
    pairs(['seven'],['four'],-53)
    pairs(['seven'],stops,-98)
    pairs(['four'],['seven'],-12)
    pairs(['one'],['one'],-23)
    pairs(['one'],['seven'],-21)
    pairs(['two','three','five'],['one'],-16)
    pairs(['colon'],['one'],-14)
    pairs(['seven'],['one'],18)
    pairs(['one'],stops,-19)

def features(d):
    classes=defaultdict(list)
    for name,g in d.glyphs.items():
        classes[g.key].append(name)
    lines=['languagesystem DFLT dflt;','languagesystem latn dflt;']
    def cls(names):
        return '['+' '.join(names)+']'
    def feature(tag,body):
        lines.extend([f'feature {tag} {{',*body,'} '+tag+';'])
    for key in sorted({k for p in d.kern for k in p}):
        assert classes[key],key
        lines.append('@k_'+key+' = '+cls(classes[key])+';')
    for s in ('','tnum','numr','dnom','sups','subs'):
        lines.append('@'+(s or 'figs')+' = '+cls(n+('.'+s if s else '') for n in d.digits)+';')
    small=[name for name in d.mark_types if name.endswith('.narrow')]
    normal=[n.split('.')[0] for n in small]
    feature('ccmp',[
        f"sub [I i dotlessi] {cls(normal)}' by {cls(small)};",
        "sub [L l] uni030C' by caron.side;",
        "sub [D d T t] uni030C' by caron.cap;",
        "sub [G g K k L l N n R r] uni0327' by uni0326;",
    ])
    lines.append('table GDEF { LigatureCaretByPos T_T %d; } GDEF;' % (d['T_T'].advance//2))
    # TT is deliberately available to all four input case combinations.
    feature('liga',['sub [T t] [T t] by T_T;'])
    for variant in ('tnum','sups','subs','numr','dnom'):
        feature(variant,[f'sub @figs by @{variant};'])
    feature('pnum',['sub @tnum by @figs;'])
    # Contextual diagonal fractions. Restrict changes to runs touching
    # a slash when frac is explicitly enabled by the application.
    feature('frac',[
        "lookup FlagSlash { sub @figs slash' @figs by fraction; } FlagSlash;",
        "lookup Numerators { rsub @figs' [fraction @numr] by @numr; } Numerators;",
        "lookup Denominators { sub [fraction @dnom] @figs' by @dnom; } Denominators;",
    ])
    feature('kern',['lookupflag IgnoreMarks;']+[f'pos @k_{a} @k_{b} {v};'
            for (a,b),v in sorted(d.kern.items()) if v])
    for name,tag in d.mark_types.items():
        lines.append(f'markClass {name} <anchor 0 0> @mark_{tag};')
    feature('mark',['pos base '+name+' '+' '.join(
        f'<anchor {x} 0> mark @mark_{tag}' for tag,x in anchors.items())+';'
        for name,anchors in d.anchors.items()])
    return '\n'.join(lines)
