"""Spacing classes, pair kerning and OpenType layout for both cuts."""
from collections import defaultdict
from itertools import product
from math import ceil, exp, log
from string import ascii_uppercase
from fontTools.pens.freetypePen import FreeTypePen

# One pixel spans four design units. The extra rows include upper and lower
# marks, and the horizontal padding catches overhanging accents on I.
CAP_ROWS=slice((976-700)//4,976//4)
PAD=8

def edges(g):
    """Distances from the two advance edges to ink, every four units from y=976 to -224."""
    pen=FreeTypePen(None)
    g.outline.draw(pen)
    width=ceil(g.advance/4)+2*PAD
    buf,_=pen.buffer(width,300,(.25,0,0,.25,PAD,56))
    left,right=[],[]
    for i in range(0,len(buf),width):
        row=buf[i:i+width]
        start=width-len(row.lstrip(b'\0'))
        end=len(row.rstrip(b'\0'))
        if end:
            left.append(4*(start-PAD+1-row[start]/255))
            right.append(g.advance-4*(end-PAD-1+row[end-1]/255))
        else:
            left.append(1000)
            right.append(1000)
    return left,right

def envelope(edge,step=3):
    # Limit the contribution of deep recesses, e.g. below the arm of F.
    p=edge.copy()
    for i in range(1,len(p)):
        p[i]=min(p[i],p[i-1]+step)
    for i in reversed(range(len(p)-1)):
        p[i]=min(p[i],p[i+1]+step)
    return p

def space(d):
    letters=list(ascii_uppercase)+['T_T','AE','OE','IJ','Thorn','Oslash','Tbar','Ldot','Lslash','Hbar']
    stops='.,…„'
    quotes='\'"‘’'
    signs=stops+quotes+'-/:;()«»'
    keys={c:d[d.cmap[ord(c)]].key for c in signs}
    # Measure the base shapes within the cap height. Use the outermost ink
    # of *all* class members for clearance, including accents and brackets.
    models=letters+d.digits+[d.cmap[ord(c)] for c in signs]
    profiles={d[n].key:edges(d[n]) for n in models}
    optical={k:tuple(envelope(p[CAP_ROWS]) for p in v) for k,v in profiles.items()}
    guard=profiles.copy()
    for name,g in d.glyphs.items():
        if g.key not in guard or name in models or len(g.components)==1:
            continue
        l,r=edges(g)
        left,right=guard[g.key]
        guard[g.key]=list(map(min,left,l)),list(map(min,right,r))
    # Extend the safety check into neighbouring rows at 45 degrees.
    for k,(l,r) in guard.items():
        guard[k]=l,envelope(r,4)

    def closest(profiles,a,b):
        return min(x+y for x,y in zip(profiles[a][1],profiles[b][0]))

    def pair(a,b,target,minimum,strength,*,floor=-200,threshold=10,safety=60):
        # A soft minimum gives long parallel strokes more influence than
        # isolated corners. Keep some of the designed sidebearings, too.
        gaps=[x+y for x,y in zip(optical[a][1],optical[b][0])]
        distance=-70*log(sum(exp(-g/70) for g in gaps)/len(gaps))
        kern=5*round(strength*(target-distance)/5)
        if abs(kern)<threshold:
            kern=0
        limit=max(floor,minimum-closest(profiles,a,b),safety-closest(guard,a,b))
        kern=max(kern,5*ceil(limit/5))
        if kern:
            d.kern[a,b]=kern

    overhang=('W','V','Y','T','T_T')
    round_left=('C','G','O','Q','OE')
    for a,b in product(letters,repeat=2):
        target=d.pick(210,220)
        minimum=d.pick(114,120)
        floor=-200
        # Projecting arms and diagonal tips need more air at the cap line,
        # except after K whose upper arm already sits well inside its lower leg.
        if (a in overhang or b in overhang) and a!='K':
            minimum+=14
        # A horizontal scan understates the proximity of the Q tail below
        # the baseline, and of the diagonal that skims the bowl in PX.
        if a=='Q' or (a=='P' and b=='X'):
            minimum+=18
        if a=='S' and b in overhang:
            floor=74-d[a].right-d[b].left
        # The isolated I needs less air than a full-width H. Balance the
        # open foot of F/P against the diagonal leg of R and round bowls.
        if a=='I' or b=='I':
            target-=12
        if a=='R' and b in round_left:
            target+=34
        if a in ('F','P'):
            target-=24
        if a in ('D','O') and b in round_left:
            target-=22
        if a in ('L','Lslash'):
            target-=14
        pair(a,b,target,minimum,.78,floor=floor)
    for a,b in product(d.digits,repeat=2):
        pair(a,b,d.pick(184,192),d.pick(100,106),.72,threshold=5)
    for a in letters+d.digits:
        for c in signs:
            target=166 if c in stops+quotes+':;' else 182
            if c not in '(«':
                pair(a,keys[c],target,96,.55,floor=-135,threshold=25,safety=92)
            if c not in ')»':
                pair(keys[c],a,target,96,.55,floor=-135,threshold=25,safety=92)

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
