"""Lining and tabular figures, punctuation, currency, mathematical and text signs."""
from drawing import *
from figures import FIGURES

def ink(d,char,p,l=64,r=None,*,name=None,key=None):
    return d.add(name or glyphname(char),p,l,r,char=char,key=key)

def lighter(d,p,amount=11,match=True):
    p=path(p)
    if not d.light:
        return p
    q=thin(p,amount)
    if match:
        # Keep cap and baseline alignment when insetting the contours.
        a,b,c,e=p.bounds
        f,g,h,i=q.bounds
        s=(e-b)/(i-g)
        return scale(q,1,s,a-f,b-g*s)
    return q

def figures(d):
    d.digits=[glyphname(c) for c in '0123456789']
    for char,(left,right,data) in FIGURES.items():
        p=lighter(d,data,11)
        n=glyphname(char)
        g=ink(d,char,p,left,right)
        x=round((700-width(p))*.5)+(-10 if char=='1' else 0)
        d.add(n+'.tnum',p,x,advance=700,key='tabular')
        # Figures used for scientific notation, ordinals and diagonal fractions.
        mini=scale(p,.61,.58)
        side=39
        wide=round(width(mini))+side*2
        for suff,y in [('sups',319),('subs',-119),('numr',294),('dnom',0)]:
            cp=('⁰¹²³⁴⁵⁶⁷⁸⁹' if suff=='sups' else '₀₁₂₃₄₅₆₇₈₉' if suff=='subs' else '')
            code=cp[int(char)] if cp else ''
            d.add(n+'.'+suff,offset(mini,0,y),side,advance=wide,char=code,key='smallfig')
    frac=poly(-104,-8,-30,-8,315,708,241,708)
    d.add('fraction',frac,advance=211,char='⁄')
    for ch,num,den in [('¼','1','4'),('½','1','2'),('¾','3','4'),('⅓','1','3'),('⅔','2','3'),
                       ('⅛','1','8'),('⅜','3','8'),('⅝','5','8'),('⅞','7','8'),
                       ('⅕','1','5'),('⅖','2','5'),('⅗','3','5'),('⅘','4','5'),
                       ('⅙','1','6'),('⅚','5','6'),('⅐','1','7'),('⅑','1','9'),('⅒','1','10')]:
        parts=[glyphname(num)+'.numr','fraction']+[glyphname(c)+'.dnom' for c in den]
        x=0
        shapes=[]
        for n in parts:
            shapes.append(offset(d[n].outline,x))
            x+=d[n].advance
        d.add(glyphname(ch),group(*shapes),advance=x,char=ch,key='smallfig')

def punctuation(d):
    v,h=d.v,d.h
    pick=d.pick
    rad=pick(64,58)
    add=lambda *a,**kw: ink(d,*a,**kw)
    dot=ellipse(0,rad-3,rad)
    comma=poly(-9,119,125,119,49,-100,-42,-100)
    add('.',dot,66,66)
    add(',',comma,45,43)
    add(':',group(dot,offset(dot,0,350)),72)
    add(';',group(comma,offset(dot,69,350)),49,53)
    add('…',group(dot,offset(dot,257),offset(dot,514)),66)
    add('·',offset(dot,0,353-rad),77)
    add('•',ellipse(0,350,112),92)
    add('!',group(dot,rect(-v/2,220,v/2,700)),85)
    quest=lighter(d,'M0 700 H264 C391 700 479 622 479 511 C479 407 399 332 295 323 V213 H186 V419 H258 C324 419 369 456 369 510 C369 564 324 597 258 597 H0 Z')
    add('?',group(quest,offset(dot,239)),55,68)
    add('¡',flipy(d['exclam'].outline),85)
    add('¿',flipy(flipx(d['question'].outline,500)),68,55)
    line=pick(89,80)
    for char,w,side in [('-',320,60),('‐',320,60),('‑',320,60),('‒',560,70),('–',520,65),('—',870,65),('―',890,55)]:
        add(char,rect(0,350-line/2,w,350+line/2),side,key='hyphen')
    add('_',rect(0,-124,620,-124+line),0)
    add('|',rect(0,-120,line,805),99)
    add('¦',group(rect(0,-120,line,267),rect(0,426,line,805)),99)
    slash=poly(0,-59,pick(98,86),-59,pick(477,465),759,379,759)
    add('/',slash,27)
    add(chr(92),flipx(slash,477),27)
    add("'",rect(0,467,v-9,700),76)
    double=lambda p,x:group(p,offset(p,x))
    add('"',double(rect(0,467,v-9,700),v+77),69)
    right=poly(47,700,174,700,86,487,0,487)
    left=flipy(flipx(right,174),1187)
    for ch,p in [('’',right),('‘',left),('‚',offset(right,0,-580)),('‛',flipx(right,174)),
                 ('”',double(right,210)),('“',double(left,210)),('„',offset(double(right,210),0,-580)),
                 ('‟',double(flipx(right,174),210))]:
        add(ch,p,43,43,key=('openquote' if ch in '‘“‛‟' else 'lowquote' if ch in '„‚' else 'closequote'))
    prime=poly(0,430,79,430,209,700,90,700)
    for i,c in enumerate('′″‴'):
        add(c,group(*(offset(prime,j*182) for j in range(i+1))),43)
    guill=poly(0,322,184,544,296,544,121,322,296,100,184,100)
    for n,p in enumerate([guill,double(guill,225)]):
        add('‹«'[n],p,50,key='guillemotleft')
        add('›»'[n],flipx(p,width(p)),50,key='guillemotright')
    paren=lighter(d,'M228 817 H347 C198 684 112 516 112 333 C112 150 198 -18 347 -151 H228 C90 -35 10 131 10 333 C10 535 90 701 228 817 Z')
    brace=lighter(d,'M365 811 V727 H298 C247 727 218 697 218 643 V503 C218 420 187 363 126 332 C187 303 218 246 218 164 V24 C218 -30 247 -60 298 -60 H365 V-144 H283 C181 -144 121 -83 121 18 V158 C121 240 88 289 0 289 V376 C88 376 121 425 121 507 V649 C121 750 181 811 283 811 Z')
    b=pick(93,84)
    square=poly(0,-142,0,808,267,808,267,808-b,b,808-b,b,b-142,267,b-142,267,-142)
    for a,z,p in [('(',')',paren),('[',']',square),('{','}',brace)]:
        add(a,p,69,60,key='parenleft')
        add(z,flipx(p,width(p)),60,69,key='parenright')
    star=union(*[rotate(rect(-pick(42,38),-214,pick(42,38),214),a) for a in [0,60,120]])
    add('*',offset(star,0,492),52)
    add('†',union(rect(145,-74,145+b,708),rect(0,427,290+b,427+b)),64)
    add('‡',union(rect(145,-74,145+b,708),rect(0,453,290+b,453+b),rect(0,117,290+b,117+b)),64)
    add('§',lighter(d,'M112 -80 V12 H359 C415 12 452 38 452 77 C452 110 430 129 374 148 L168 217 C64 252 15 303 15 387 C15 445 45 492 93 523 C71 549 61 581 61 615 C61 706 133 766 249 766 H491 V675 H247 C193 675 161 652 161 615 C161 581 182 563 236 545 L433 479 C533 446 580 392 580 312 C580 249 549 199 504 168 C535 139 552 109 552 68 C552 -19 474 -80 362 -80 Z M178 467 C139 453 117 426 117 390 C117 350 140 326 207 304 L414 235 C455 251 478 278 478 311 C478 355 451 377 389 397 Z'),63)
    pil=path('M258 700 H546 V609 H493 V-90 H398 V609 H302 V-90 H210 V256 C95 270 16 359 16 476 C16 601 115 700 258 700 Z')
    add('¶',pil,62,47)
    s=pick(84,74)
    hashbar=poly(0,-18,s,-18,s+135,718,135,718)
    add('#',union(offset(hashbar,73),offset(hashbar,308),
                  rect(45,415,630,415+s),rect(0,192,585,192+s)),51)
    amp=path('M530 0 H675 L529 152 L656 349 H531 L456 228 L317 369 C414 414 462 461 462 543 C462 635 382 706 279 706 C163 706 89 632 89 540 C89 466 121 424 156 386 C54 342 0 280 0 193 C0 74 105 -7 243 -7 C342 -7 405 30 462 78 Z')
    upper=path('M245 441 C211 474 195 504 195 538 C195 580 231 612 278 612 C322 612 357 582 357 542 C357 496 317 472 245 441 Z')
    lower=path('M230 312 L394 148 C354 108 303 88 243 88 C165 88 109 132 109 193 C109 241 148 280 230 312 Z')
    add('&',lighter(d,cut(amp,group(upper,lower))),67,44)
    add('@',lighter(d,cut(path('M703 -40 C637 -84 554 -111 455 -111 C200 -111 0 76 0 316 C0 560 194 750 446 750 C697 750 881 586 881 354 C881 206 807 100 695 100 C623 100 585 126 564 165 C528 122 475 98 412 98 C296 98 202 191 202 317 C202 442 295 537 412 537 C466 537 513 518 548 486 V525 H636 V271 C636 207 655 185 699 185 C755 185 790 246 790 354 C790 539 648 665 446 665 C244 665 94 516 94 316 C94 123 248 -26 455 -26 C540 -26 610 -5 661 31 Z'),ellipse(423,317,126,133)),8),55)

def symbols(d):
    pick=d.pick
    add=lambda *a,**kw: ink(d,*a,**kw)
    w=pick(88,80)
    half=w/2
    hz=rect(0,350-half,538,350+half)
    plus=union(hz,rect(269-half,81,269+half,619))
    add('+',plus,75)
    add('−',hz,75)
    add('×',rotate(plus,45,269,350),101)
    add('±',union(offset(scale(plus,.91,.91),18,78),rect(0,10,530,10+w)),75)
    add('÷',group(hz,ellipse(269,563,60),ellipse(269,137,60)),75)
    eq=group(offset(hz,0,100),offset(hz,0,-100))
    add('=',eq,75)
    add('≠',union(eq,poly(83,38,172,38,453,662,364,662)),75)
    add('¬',poly(0,484,531,484,531,207,531-w,207,531-w,484-w,0,484-w),72)
    lt=poly(0,303,0,397,517,629,517,525,124,350,517,175,517,71)
    for i,shape in enumerate([lt,flipx(lt,517)]):
        add('<>'[i],shape,73)
        add('≤≥'[i],group(scale(shape,1,.83,0,158),rect(0,3,517,3+w)),73)
    tilde=lighter(d,'M0 279 C12 394 71 449 160 449 C248 449 341 355 404 355 C440 355 463 378 471 425 H560 C549 310 488 255 399 255 C310 255 220 349 157 349 C121 349 99 326 89 279 Z',9)
    add('~',tilde,58)
    add('≈',group(offset(tilde,0,118),offset(tilde,0,-118)),58)
    add('^',poly(0,303,213,700,327,700,540,303,429,303,270,599,110,303),55)
    add('°',ring(156,550,155,pick(76,68)),54)
    perc=group(ring(147,558,147,pick(76,69)),ring(536,142,147,pick(76,69)),
               poly(80,0,173,0,603,700,510,700))
    add('%',perc,54)
    add('‰',group(perc,ring(874,142,147,pick(76,69))),54)
    # Currency signs
    s=align(scale(d['S'].outline,.88,.90,y=35),0)
    add('$',union(s,rect(-39,558,39,786),rect(-39,-86,39,153)),60)
    c=align(scale(d['C'].outline,.86,.90,y=35),0)
    add('¢',union(c,rect(-27,-72,54,751)),55)
    e=offset(d['C'].outline,35)
    add('€',union(e,rect(0,386,539,386+w-10),rect(0,236,483,236+w-10)),44,53)
    lb=lighter(d,'M0 0 V101 H91 V293 H0 V386 H91 V480 C91 615 184 706 335 706 C438 706 511 663 554 600 L469 538 C439 584 397 605 336 605 C250 605 200 559 200 481 V386 H439 V293 H200 V101 H585 V0 Z')
    add('£',lb,55)
    yen=align(scale(d['Y'].outline,.91,1),0)
    add('¥',union(yen,rect(-249,254,249,331),rect(-249,127,249,204)),22)
    currency=union(ring(0,0,236,w),*[rotate(rect(200,-43,337,43),a) for a in (45,135,225,315)])
    add('¤',offset(currency,0,350),65)
    # Arrows share a stem and a clipped 45-degree head.
    arrow=poly(0,350-half,559-half,350-half,319,113,382,50,682,350,
               382,650,319,587,559-half,350+half,0,350+half)
    for a,ch in enumerate('→↗↑↖←↙↓↘'):
        add(ch,rotate(arrow,a*45,341.5,350),69)
    twin=union(offset(arrow,222),flipx(arrow,682))
    add('↔',twin,65)
    add('↕',rotate(twin,90,452,350),65)
    add('∙',ellipse(0,350,84),81)
    add('◊',cut(poly(0,350,233,706,329,706,562,350,329,-6,233,-6),
                poly(106,350,281,614,456,350,281,86)),58)
    add('■',rect(0,37,626,663),68)
    add('□',cut(rect(0,37,626,663),rect(w,37+w,626-w,663-w)),68)
    add('◆',poly(0,350,350,700,700,350,350,0),50)
    add('●',ellipse(0,350,313),66)
    add('○',ring(0,350,313,w),66)
    for char,model in [('©','C'),('®','R')]:
        center=align(scale(d[model].outline,.515,.515,y=169.75),0)
        if char=='©':
            center=offset(center,-10)
        add(char,group(ring(0,350,370,69),center),62)
    add('™',group(scale(d['T'].outline,.49,.5,y=350),scale(d['M'].outline,.49,.5,x=355,y=350)),45)
    add('№',group(d['N'].outline,ring(1030,510,194,81),rect(828,141,1232,220)),105,56)
    add('℗',group(ring(0,350,370,69),align(scale(d['P'].outline,.515,.515,y=169.75),14)),62)
    add('ª',scale(d['A'].outline,.55,.57,y=301),47)
    add('º',scale(d['O'].outline,.56,.57,y=301),47)

def draw(d):
    figures(d)
    punctuation(d)
    symbols(d)
    technical(d)
    for name,ch,x in [
        ('nbspace',0xa0,d['space'].advance),('enspace',8194,500),('emspace',8195,1000),
        ('threeperemspace',8196,333),('fourperemspace',8197,250),('sixperemspace',8198,167),
        ('figurespace',8199,700),('punctuationspace',8200,d['period'].advance),
        ('thinspace',8201,185),('hairspace',8202,83),('narrownbspace',8239,185)]:
        d.space(name,ch,x)
    d.space('softhyphen',0xad,0)
    # Consistent spacing keeps columns of mathematical operators aligned.
    for symbol in '+−×±÷=≠¬<>≤≥≈':
        g=d[d.cmap[ord(symbol)]]
        g.outline=offset(g.outline,round((688-g.advance)/2))
        g.advance=688

def technical(d):
    # Supplemental mathematical and currency signs.
    add=lambda *a,**kw: ink(d,*a,**kw)
    w=d.pick(94,85)
    f=lighter(d,'M0 -126 V-32 H65 C112 -32 138 -9 145 38 L185 298 H83 V392 H200 L223 533 C241 649 302 700 418 700 H523 V606 H427 C361 606 336 583 326 526 L305 392 H440 V298 H290 L248 27 C231 -81 181 -126 73 -126 Z')
    add('ƒ',f,37,48)
    integral=lighter(d,'M0 -126 V-30 H55 C129 -30 153 1 153 83 V535 C153 675 219 739 362 739 H424 V643 H369 C291 643 259 615 259 535 V83 C259 -62 195 -126 55 -126 Z')
    add('∫',integral,49)
    add('√',poly(0,346,146,346,248,112,519,761,619,761,298,-8,194,-8,86,254,0,254),41)
    add('∑',poly(0,0,0,w,245,363,0,700-w,0,700,592,700,592,700-w,137,700-w,
                 375,363,134,w,592,w,592,0),57)
    add('∏',poly(0,700,626,700,626,0,626-w,0,626-w,700-w,w,700-w,w,0,0,0),87)
    add('π',poly(0,522,592,522,592,522-w,496,522-w,496,0,496-w,0,
                 496-w,522-w,105+w,522-w,105+w,0,105,0,105,522-w,0,522-w),50)
    delta=poly(0,0,312,700,423,700,735,0)
    add('∆',cut(delta,poly(146,w,368,582,589,w)),35)
    omega=lighter(d,'M0 0 V101 H117 C46 158 6 246 6 350 C6 545 162 705 362 705 C562 705 718 545 718 350 C718 246 678 158 607 101 H724 V0 H444 V116 C544 152 610 236 610 350 C610 490 501 602 362 602 C223 602 114 490 114 350 C114 236 180 152 280 116 V0 Z')
    add('Ω',omega,58)
    d.alias('Omega',glyphname('Ω'),char='Ω')
    inf=path('M391 426 C458 520 520 561 607 561 C722 561 812 474 812 350 C812 226 722 139 607 139 C520 139 458 180 391 274 C324 180 262 139 175 139 C60 139 -30 226 -30 350 C-30 474 60 561 175 561 C262 561 324 520 391 426 Z')
    eye=path('M334 350 C274 435 234 472 176 472 C114 472 65 422 65 350 C65 278 114 228 176 228 C234 228 274 265 334 350 Z')
    add('∞',lighter(d,cut(inf,group(eye,flipx(eye,782))),9),59)
    partial=path('M85 640 C141 686 203 707 275 707 C469 707 565 556 565 357 C565 127 462 -7 270 -7 C123 -7 5 102 5 249 C5 393 119 498 263 498 C345 498 422 462 458 401 C457 531 389 614 271 614 C223 614 182 599 141 567 Z')
    add('∂',lighter(d,cut(partial,ellipse(274,247,165,161)),10),65)
