"""Baukunst Wien. The wide A, small D, low W and open, hooked G are intentional."""
from drawing import *

def draw(d):
    pick=d.pick
    add=d.add
    v,h=d.v,d.h
    side=pick(106,112)
    mid=pick(348,346)
    high=mid+h
    top=700-h
    # The A's two sides have slightly different pitches. The same angle
    # and flat crown recur, inverted, in the V and both sides of the W.
    if d.light:
        a=poly(0,0,295,700,508,700,804,0,694,0,544,350,258,350,109,0)
        eye=poly(298,442,504,442,434,609,369,609)
    else:
        a=poly(0,0,290,700,507,700,812,0,690,0,537,350,265,350,120,0)
        eye=poly(307,451,493,451,429,600,366,600)
    add('A',cut(a,eye),17,17)

    # Unequal radii in the B and S echo the two different heights of the E.
    bt=pick(351,365)
    br=pick(529,545)
    bw=pick(631,647)
    low=pick(411,424)
    join=pick(503,517)
    b=path(f'M0 0 V700 H{bt} C{bt+102} 700 {br} 623 {br} 524 '
           f'C{br} 489 {join+17} 456 {join} 429 '
           f'C{bw-53} 394 {bw} 317 {bw} 221 '
           f'C{bw} 98 {low+122} 0 {low} 0 Z')
    bi=path(f'M{v} {top} H{bt-4} C{bt+38} {top} {br-v} 566 {br-v} 524 '
            f'C{br-v} 482 {bt+38} {high} {bt-4} {high} H{v} Z')
    bj=path(f'M{v} {mid} H{low-7} C{low+60} {mid} {bw-v} 294 {bw-v} 225 '
            f'C{bw-v} 157 {low+60} {h} {low-7} {h} H{v} Z')
    add('B',cut(b,group(bi,bj)),pick(83,96),66)

    # Narrow semicircular D from DIE, with a tiny flat before the arc.
    dw=pick(514,520)
    root=dw-350
    d_outer=path(f'M0 0 V700 H{root} C{root+194} 700 {dw} 543 {dw} 350 '
                 f'C{dw} 157 {root+194} 0 {root} 0 Z')
    d_inner=path(f'M{v} {h+2} V{top-2} H{root} C{root+134} {top-2} {dw-v} 485 {dw-v} 350 '
                 f'C{dw-v} 215 {root+134} {h+2} {root} {h+2} Z')
    add('D',cut(d_outer,d_inner),side,59)

    ew=pick(540,622)
    arm=ew-pick(38,37)
    add('E',poly(0,0,0,700,arm,700,arm,top,v,top,v,high,arm,high,
                 arm,mid,v,mid,v,h,ew,h,ew,0),side,pick(70,92))
    add('F',poly(0,0,0,700,arm,700,arm,top,v,top,v,high,arm-26,high,
                 arm-26,mid,v,mid,v,0),side,50)
    add('I',rect(0,0,pick(111,v),700),114,117)

    if d.light:
        k=poly(0,0,0,700,v,700,v,358,451,700,593,700,329,443,721,0,588,0,
               256,375,v,221,v,0)
    else:
        k=poly(0,0,0,700,v,700,v,354,462,700,619,700,342,429,712,0,565,0,
               264,353,v,202,v,0)
    add('K',k,side,39)
    nw=pick(632,620)
    add('N',poly(0,0,0,700,v,700,nw-v,pick(258,251),nw-v,700,nw,700,
                 nw,0,nw-v,0,nw-v,pick(100,99),v,pick(542,552),v,0),side,side)

    ow=pick(710,704)
    o=ring(ow/2,350,ow/2,v,355,h+4)
    add('O',o,59,59)
    # P and R share a shallow upper bowl and a flat, long counter.
    rw=pick(585,621)
    rt=pick(409,443)
    leg=pick(612,661)
    r=path(f'M0 0 V700 H{rt} C{rt+99} 700 {rw} 621 {rw} {(700+mid)/2} '
           f'C{rw} 428 {rt+99} {mid} {rt} {mid} H{v} V0 Z')
    ri=path(f'M{v} {high} H{rt-4} C{rt+38} {high} {rw-v} 482 {rw-v} 524 '
            f'C{rw-v} 566 {rt+38} {top} {rt-4} {top} H{v} Z')
    r=cut(r,ri)
    add('P',r,side,54)
    add('R',union(r,poly(pick(274,325),375,pick(398,439),375,
                         leg,0,pick(488,546),0)),side,pick(111,95))
    sw=pick(665,661)
    st=pick(499,507)
    sb=pick(442,439)
    sm=pick(344,345)
    sh=sm+h
    ss=pick(181,179)
    s=path(f'M0 0 H{sb} C{sb+125} 0 {sw} 100 {sw} {sh/2} '
           f'C{sw} {sh-99} {sb+125} {sh} {sb} {sh} H{ss+3} '
           f'C{ss-39} {sh} {v} 479 {v} {(top+sh)/2} '
           f'C{v} 566 {ss-39} {top} {ss+3} {top} H{st} V700 H{ss} '
           f'C81 700 0 621 0 {(700+sm)/2} C0 424 81 {sm} {ss} {sm} H{sb-6} '
           f'C{sb+61} {sm} {sw-v} 291 {sw-v} {(sm+h)/2} '
           f'C{sw-v} 157 {sb+61} {h} {sb-6} {h} H0 Z')
    add('S',s,74,72)
    tw=pick(612,622)
    add('T',poly(0,700,tw,700,tw,top,(tw+v)/2,top,(tw+v)/2,0,
                 (tw-v)/2,0,(tw-v)/2,top,0,top),24,24)
    # The T pair in OTTO is a single rail with two closely spaced stems.
    tt=pick(834,818)
    inset=pick(192,193)
    add('T_T',poly(0,700,tt,700,tt,top,tt-inset,top,tt-inset,0,
                   tt-inset-v,0,tt-inset-v,top,inset+v,top,inset+v,0,
                   inset,0,inset,top,0,top),24,24,key='T')

    uw=pick(634,636)
    uv=pick(106,97)
    bottom=h-5
    u=path(f'M0 700 H{uv} V312 C{uv} 192 {uw/2-120} {bottom} {uw/2} {bottom} '
           f'C{uw/2+120} {bottom} {uw-uv} 192 {uw-uv} 312 V700 H{uw} V312 '
           f'C{uw} 134 {uw/2+178} -5 {uw/2} -5 C{uw/2-178} -5 0 134 0 312 Z')
    add('U',u,98,98)
    # Each outer stroke has parallel edges on a 3:7 slope. The short
    # inner strokes are also parallel, a little lighter at the joins.
    if d.light:
        w=poly(0,700,107,700,356,119,452,348,548,348,644,119,893,700,1000,700,
               700,0,596,0,500,229,404,0,300,0)
    else:
        w=poly(0,700,120,700,363,133,452,350,558,350,647,133,890,700,1010,700,
               710,0,594,0,505,217,416,0,300,0)
    add('W',w,13,13)
    zw=pick(636,646)
    za=zw-34
    step=pick(147,134)
    add('Z',poly(0,0,0,h,za-step,top,10,top,10,700,za,700,za,top,
                 step,h,zw,h,zw,0),64,58)
    # G's short right side terminates vertically and never crosses the counter.
    g=path(f'M566 637 C508 681 434 705 355 705 C159 705 0 546 0 350 '
           f'C0 154 159 -5 355 -5 C467 -5 569 46 635 122 '
           f'H714 V347 H{714-v-3} C{711-v} 210 493 {bottom} 355 {bottom} '
           f'C{355-(355-v)*.553} {bottom} {v} {350-(350-bottom)*.553} {v} 350 '
           f'C{v} {350+(350-bottom)*.553} {355-(355-v)*.553} {700-bottom} 355 {700-bottom} '
           f'C411 {700-bottom} 461 {pick(586,595)} {pick(502,508)} {pick(550,558)} Z')
    add('G',g,59,76)

    # Construct the eleven absent capitals from the same stroke vocabulary.
    c=path(f'M{pick(645,642)} 555 C581 647 474 705 355 705 '
           f'C159 705 0 546 0 350 C0 154 159 -5 355 -5 '
           f'C474 -5 581 53 {pick(645,642)} 145 L{pick(555,561)} {pick(209,201)} '
           f'C{pick(511,515)} {pick(145,137)} 437 {bottom} 355 {bottom} '
           f'C{355-(355-v)*.553} {bottom} {v} {350-(350-bottom)*.553} {v} 350 '
           f'C{v} {350+(350-bottom)*.553} {355-(355-v)*.553} {700-bottom} 355 {700-bottom} '
           f'C437 {700-bottom} {pick(511,515)} {pick(555,563)} {pick(555,561)} {pick(491,499)} Z')
    add('C',c,59,56)
    hw=pick(632,631)
    add('H',poly(0,0,0,700,v,700,v,high,hw-v,high,hw-v,700,hw,700,
                 hw,0,hw-v,0,hw-v,mid,v,mid,v,0),side,side)
    jw=pick(527,534)
    j=path(f'M0 256 H{v} C{v} 166 {jw/2-91} {bottom} {jw/2} {bottom} '
           f'C{jw/2+91} {bottom} {jw-v} 166 {jw-v} 265 V700 H{jw} V265 '
           f'C{jw} 113 {jw/2+151} -5 {jw/2} -5 C{jw/2-151} -5 0 107 0 256 Z')
    add('J',j,36,side)
    add('L',poly(0,0,0,700,v,700,v,h,ew-7,h,ew-7,0),side,39)
    mw=pick(828,818)
    mc=mw/2
    # A flat inner crotch, following W and the shape of the A.
    m=poly(0,0,0,700,v+18,700,mc,pick(304,291),mw-v-18,700,mw,700,mw,0,
           mw-v,0,mw-v,pick(538,551),mc+46,pick(190,182),mc-46,pick(190,182),
           v,pick(538,551),v,0)
    add('M',m,side,side)
    q=union(o,poly(360,236,360+pick(143,130),236,740,-48,740-pick(143,130),-48))
    add('Q',q,59,32)
    vw=pick(770,764)
    vc=vw*.5
    add('V',poly(0,700,pick(123,109),700,vc,pick(94,87),vw-pick(123,109),700,
                 vw,700,vc+77,0,vc-77,0),15,15)
    xw=pick(698,686)
    xc=xw/2
    s=pick(139,126)
    add('X',poly(0,0,xc-s/2,360,12,700,12+s,700,xc,360+1.29*s/2,
                 xw-12-s,700,xw-12,700,xc+s/2,360,xw,0,xw-s,0,
                 xc,360-1.29*s/2,s,0),30,30)
    yw=pick(732,724)
    yc=yw/2
    add('Y',poly(0,700,pick(141,127),700,yc,pick(400,389),yw-pick(141,127),700,
                 yw,700,yc+v/2,291,yc+v/2,0,yc-v/2,0,yc-v/2,291),17,17)
