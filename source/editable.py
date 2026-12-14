"""Write editable UFO 3 sources with quadratic segments converted to cubics."""
from types import SimpleNamespace
from fontTools.ufoLib import UFOWriter, UFOReader
from fontTools.pens.pointPen import SegmentToPointPen
from fontTools.pens.qu2cuPen import Qu2CuPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.recordingPen import RecordingPointPen
from build import ROOT, FAMILY, VERSION, COPYRIGHT, LICENSE, LICENSE_URL, build_design, flatten, names

UFO=ROOT/'Editable'

def write_source(d,fea):
    ufo=UFO/(names(d)['psName']+'.ufo')
    major,minor=map(int,VERSION.split('.'))
    info=SimpleNamespace(familyName=FAMILY,styleName=d.style,styleMapFamilyName=names(d)['familyName'],
        styleMapStyleName='regular',unitsPerEm=1000,ascender=975,descender=-225,
        xHeight=700,capHeight=700,italicAngle=0,versionMajor=major,versionMinor=minor,
        copyright=COPYRIGHT,openTypeNameLicense=LICENSE,openTypeNameLicenseURL=LICENSE_URL,
        openTypeNameDescription=names(d)['description'],openTypeNameSampleText=names(d)['sampleText'],
        openTypeOS2WeightClass=d.weight,openTypeOS2WidthClass=5,openTypeOS2Type=[],
        openTypeOS2Selection=[7],openTypeOS2VendorID='BWIE',postscriptFontName=names(d)['psName'],
        openTypeOS2TypoAscender=975,openTypeOS2TypoDescender=-225,openTypeOS2TypoLineGap=0,
        openTypeOS2WinAscent=975,openTypeOS2WinDescent=225,openTypeHheaAscender=975,
        openTypeHheaDescender=-225,openTypeHheaLineGap=0,postscriptUnderlinePosition=-120,
        postscriptUnderlineThickness=56,postscriptBlueValues=[-8,0,700,708],
        postscriptStemSnapH=[d.h],postscriptStemSnapV=[d.v])
    with UFOWriter(ufo,formatVersion=3) as writer:
        writer.writeInfo(info)
        writer.writeLib({'public.glyphOrder':list(d.glyphs)})
        writer.writeFeatures(fea+'\n')
        gs=writer.getGlyphSet()
        unicodes={n:[x] for x,n in d.cmap.items()}
        for name,g in d.glyphs.items():
            obj=SimpleNamespace(width=g.advance,unicodes=unicodes.get(name,[]))
            anchors=[dict(name=tag,x=x,y=0) for tag,x in d.anchors.get(name,{}).items()]
            if name in d.mark_types:
                anchors.append(dict(name='_'+d.mark_types[name],x=0,y=0))
            obj.anchors=anchors
            def draw(points):
                if g.components:
                    for part,x,y in flatten(d,g.components):
                        points.addComponent(part,(1,0,0,1,x,y))
                else:
                    pen=Qu2CuPen(RoundingPen(SegmentToPointPen(points)),max_err=.28,all_cubic=True)
                    g.outline.draw(pen)
            gs.writeGlyph(name,obj,draw)
        gs.writeContents()
        writer.writeLayerContents()
    with UFOReader(ufo) as reader:
        glyphs=reader.getGlyphSet()
        assert len(glyphs.keys())==len(d.glyphs)
        for n in glyphs.keys():
            obj=SimpleNamespace(width=0)
            points=RecordingPointPen()
            glyphs.readGlyph(n,obj,points)
            assert obj.width==d[n].advance
            assert bool(points.value)==bool(d[n].outline.area),n
    print('Read back',len(d.glyphs),'glyphs in',ufo.name)

if __name__=='__main__':
    UFO.mkdir(exist_ok=True)
    for light in (False,True):
        write_source(*build_design(light))
