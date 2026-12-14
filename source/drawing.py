"""Drawing primitives, in 1000-em design units. Baseline 0, cap height 700, y up."""
from dataclasses import dataclass
from math import hypot, sin, cos, radians
from functools import reduce
import pathops as sk
from fontTools.svgLib.path import parse_path

def path(data):
    if isinstance(data, sk.Path):
        return data
    p = sk.Path()
    parse_path(data, p.getPen())
    return p

def clean(p):
    return sk.simplify(path(p), clockwise=False)

def group(*parts):
    p = sk.Path()
    for part in parts:
        p.addPath(path(part))
    return p

def union(*parts):
    return reduce(lambda a, b: sk.op(a, b, sk.PathOp.UNION), map(path,parts))

def cut(a, b):
    return sk.op(path(a), path(b), sk.PathOp.DIFFERENCE)

def clip(a, b):
    return sk.op(path(a), path(b), sk.PathOp.INTERSECTION)

def offset(p, x=0, y=0):
    return path(p).transform(1,0,0,1,x,y)

def scale(p, sx, sy=None, x=0, y=0):
    return path(p).transform(sx,0,0,sx if sy is None else sy,x,y)

def rotate(p, degrees, cx=0, cy=0):
    a = radians(degrees)
    c, s = cos(a), sin(a)
    return path(p).transform(c,s,-s,c,cx-c*cx+s*cy,cy-s*cx-c*cy)

def flipx(p, width):
    return scale(p,-1,1,width,0)

def flipy(p, height=700):
    return scale(p,1,-1,0,height)

def rect(x0,y0,x1,y1):
    return path(f'M{x0} {y0} H{x1} V{y1} H{x0} Z')

def poly(*xy):
    assert len(xy)%2 == 0
    return path('M'+' '.join(str(v) for v in xy)+' Z')

def ellipse(x,y,rx,ry=None):
    if ry is None:
        ry=rx
    a,b=rx*.55228475,ry*.55228475
    p=sk.Path()
    p.moveTo(x+rx,y)
    p.cubicTo(x+rx,y+b,x+a,y+ry,x,y+ry)
    p.cubicTo(x-a,y+ry,x-rx,y+b,x-rx,y)
    p.cubicTo(x-rx,y-b,x-a,y-ry,x,y-ry)
    p.cubicTo(x+a,y-ry,x+rx,y-b,x+rx,y)
    p.close()
    return p

def ring(x,y,r,stroke,ry=None,ystroke=None):
    if ry is None:
        ry=r
    if ystroke is None:
        ystroke=stroke
    q=ellipse(x,y,r-stroke,ry-ystroke)
    q.reverse()
    return group(ellipse(x,y,r,ry),q)

def bar(x1,y1,x2,y2,weight):
    dx=x2-x1
    dy=y2-y1
    s=weight/(2*hypot(dx,dy))
    a,b=dy*s,-dx*s
    return poly(x1+a,y1+b,x2+a,y2+b,x2-a,y2-b,x1-a,y1-b)

def stroke(data,weight,rounded=False):
    p=group(data)
    p.stroke(weight,sk.LineCap.BUTT_CAP,sk.LineJoin.ROUND_JOIN if rounded else sk.LineJoin.MITER_JOIN,4)
    return clean(p)

def thin(p, amount):
    if not amount:
        return p
    edge=stroke(p,amount)
    return cut(p,edge)

def width(p):
    b=path(p).bounds
    return b[2]-b[0]

def align(p, x=0, anchor=.5):
    b=path(p).bounds
    return offset(p, x-b[0]-(b[2]-b[0])*anchor)

@dataclass
class Glyph:
    outline: sk.Path
    advance: int
    # Name of spacing group. Accents and lowercase share the base's class.
    key: str
    components: tuple=()
    @property
    def bounds(self):
        return self.outline.bounds
    @property
    def center(self):
        return (self.bounds[0]+self.bounds[2])*.5
    @property
    def left(self):
        return round(self.bounds[0])
    @property
    def right(self):
        return round(self.advance-self.bounds[2])

class Design:
    def __init__(self,light=False):
        self.light=light
        self.style='Light' if light else 'Regular'
        self.weight=300 if light else 400
        self.v=98 if light else 110
        self.h=94 if light else 103
        self.glyphs={}
        self.cmap={}
        self.anchors={}
        self.mark_types={}
        self.kern={}
        self.fracs={}
        self.digits=[]
        self.pairs={}
    def pick(self,regular,light):
        return light if self.light else regular
    def __getitem__(self,name):
        return self.glyphs[name]
    def add(self,name,p,left=None,right=None,*,char=None,key=None,advance=None,components=()):
        p=clean(p)
        if left is not None:
            p=align(p,left,0)
        if advance is None:
            advance=round(p.bounds[2]+(right if right is not None else left))
        assert name not in self.glyphs, name
        self.glyphs[name]=Glyph(p,int(advance),key or name,components)
        if char is None and len(name)==1:
            char=name
        if char:
            assert ord(char) not in self.cmap, (name,char)
            self.cmap[ord(char)]=name
        return self.glyphs[name]
    def alias(self,name,model,char=None,key=None):
        g=self[model]
        return self.add(name,g.outline,advance=g.advance,char=char,key=key or g.key,
                        components=((model,0,0),))
    def space(self,name,code,advance):
        self.add(name,sk.Path(),advance=advance,char=chr(code) if code is not None else '')

def glyphname(char):
    from fontTools.agl import UV2AGL
    return UV2AGL.get(ord(char),f'uni{ord(char):04X}')
