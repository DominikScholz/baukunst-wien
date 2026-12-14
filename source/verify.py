"""Run preflight checks against the archives, including all exported glyphs."""
from base64 import b64encode
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from unicodedata import normalize
from tempfile import TemporaryDirectory
import itertools, plistlib, string, subprocess, sys
import freetype
import ots
import uharfbuzz as hb
from fontTools.ttLib import TTCollection,TTFont
from build import ROOT, FAMILY, OUT, COPYRIGHT, LICENSE, LICENSE_URL, build_design
from drawing import clip,group,offset,sk

def validate_shape(data,d):
    face=hb.Face(data)
    font=hb.Font(face)
    def shape(s,**features):
        buf=hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(font,buf,features)
        return [(font.glyph_to_string(i.codepoint),p.x_advance,p.x_offset,p.y_offset)
                for i,p in zip(buf.glyph_infos,buf.glyph_positions)]
    for case in ('Tt','tT','TT','tt'):
        assert shape(case)[0][0]=='T_T' and len(shape(case))==1
        assert len(shape(case,liga=False))==2
    assert shape('AV')!=shape('AV',kern=False)
    assert {q[1] for q in shape('0123456789',tnum=True)}=={700}
    for model in ['Straße','ÄÖÜẞ','Zażółć gęślą jaźń','Příliš žluťoučký kůň','Ľudovít','Œuvre','Știință','İstanbul']:
        assert shape(model)==shape(normalize('NFD',model)),model
        assert not any(n=='.notdef' for n,a,b,c in shape(model))
    assert [g[0] for g in shape('12/35',frac=True)]==['one.numr','two.numr','fraction','three.dnom','five.dnom']
    # Audit compiled GPOS, including both the joined and separate T pairs.
    caps=list(string.ascii_uppercase)+['TT']
    for group in (caps,list(string.digits)):
        for left,right in itertools.product(group,repeat=2):
            a,b=('T_T' if s=='TT' else d.cmap[ord(s)] for s in (left,right))
            if right=='TT' and left=='T':
                continue  # TTT shapes as T_T followed by T.
            run=shape(left+right,liga='TT' in (left,right))
            expected=d[a].advance+d[b].advance+d.kern.get((a,b),0)
            assert len(run)==2 and sum(g[1] for g in run)==expected,(left,right,run)
    if d.style=='Regular':
        assert sum(g[1] for g in shape('DIE BAUKUNST'))==8309
        assert sum(g[1] for g in shape('UNSERER ZEIT'))==8131
    else:
        assert sum(g[1] for g in shape('OTTO WAGNER'))==8076

def validate_glyphs(f,d):
    assert f['name'].getDebugName(16)==FAMILY
    assert f['name'].getDebugName(17)==d.style
    assert f['name'].getDebugName(0)==COPYRIGHT
    assert f['name'].getDebugName(13)==LICENSE
    assert f['name'].getDebugName(14)==LICENSE_URL
    assert f['OS/2'].usWeightClass==d.weight
    assert f['OS/2'].sCapHeight==700 and f['OS/2'].getCodePageRanges()>={0,1,4,7}
    assert f['head'].yMax<=f['OS/2'].usWinAscent
    assert -f['head'].yMin<=f['OS/2'].usWinDescent
    assert f['GDEF'].table.LigCaretList.Coverage.glyphs==['T_T']
    assert f.getBestCmap()==d.cmap
    for cp in ['cp1250','cp1252','cp1254','cp1257']:
        chars=bytes(range(32,256)).decode(cp,errors='ignore')
        assert all(ord(c) in d.cmap for c in chars if ord(c)!=127)
    assert len(f.getGlyphOrder())==len(d.glyphs)
    f.flavor=None
    buf=BytesIO()
    f.save(buf)
    face=freetype.Face(BytesIO(buf.getvalue()))
    validate_shape(buf.getvalue(),d)
    for px in (16,125):
        face.set_pixel_sizes(0,px)
        for gid,name in enumerate(f.getGlyphOrder()):
            assert f['hmtx'][name][0]==d[name].advance
            face.load_glyph(gid,freetype.FT_LOAD_RENDER)
            bm=face.glyph.bitmap
            if px>16:
                assert bool(bm.width*bm.rows)==bool(d[name].outline.area),name
    print('  ',d.style,len(d.glyphs),'glyphs rendered at 16 and 125 pixels')

def collisions(d):
    letters={d.cmap[cp] for cp in d.cmap if chr(cp).isalpha() and
             ('LATIN' in __import__('unicodedata').name(chr(cp),'') or cp<128)}
    for left,right in itertools.product(letters,repeat=2):
        a,b=d[left],d[right]
        shift=a.advance+d.kern.get((a.key,b.key),0)
        if b.bounds[0]+shift<a.bounds[2]:
            area=clip(a.outline,offset(b.outline,shift)).area
            assert area<.5,(left,right,area)
    print(d.style,'verified',len(letters)**2,'Latin letter pairs')

def clearance(d):
    # Independent outline check. Expand each edge with round joins so
    # diagonals, corners and marks are checked across scan lines as well.
    caps=list(string.ascii_uppercase)+['T_T']
    accents=[d.cmap[ord(c)] for c in 'ÄÖÜÉÏÀÅ']
    overhang=list('TFVWYLP')+['T_T']
    for lefts,rights,radius in [(caps,caps,100),(d.digits,d.digits,95),
                                (accents,overhang,100),(overhang,accents,100)]:
        for left in lefts:
            a=d[left]
            edge=group(a.outline)
            edge.stroke(2*radius,sk.LineCap.BUTT_CAP,sk.LineJoin.ROUND_JOIN,4)
            edge.convertConicsToQuads(.1)
            for right in rights:
                b=d[right]
                shift=a.advance+d.kern.get((a.key,b.key),0)
                if b.bounds[0]+shift<edge.bounds[2]:
                    assert clip(edge,offset(b.outline,shift)).area<.5,(left,right,radius)
    print(d.style,'verified cap, TT, accent and figure clearances')

def main():
    designs={d.style:d for d in (build_design()[0],build_design(True)[0])}
    for d in designs.values():
        collisions(d)
        clearance(d)
    with TemporaryDirectory() as tmp,ZipFile(ROOT/'BaukunstWien.zip') as archive:
        assert not archive.testzip() and len(archive.namelist())==11
        assert archive.read(FAMILY+'/OFL.txt')==(ROOT/'OFL.txt').read_bytes()
        archive.extractall(tmp)
        pkg=Path(tmp)/FAMILY
        html=(pkg/'Try Baukunst Wien.html').read_text()
        if sys.platform=='darwin':
            checker=Path(tmp)/'coretext'
            subprocess.run(['clang','-fobjc-arc','-framework','Foundation','-framework','CoreGraphics',
                            '-framework','CoreText',str(Path(__file__).with_name('coretext.m')),'-o',str(checker)],check=True)
            for pattern in ('**/*.ttf','**/*.otf','*.ttc'):
                subprocess.run([checker,*pkg.glob(pattern)],check=True,stdout=subprocess.DEVNULL)
            print('Core Text checks passed for all desktop files')
        for f in sorted(pkg.rglob('*')):
            if not f.is_file():continue
            local=ROOT/f.name if f.suffix=='.ttc' else OUT/f.relative_to(pkg)
            assert local.read_bytes()==f.read_bytes()
            if f.suffix not in {'.ttc','.ttf','.otf','.woff2'}:continue
            print(f.name)
            ots.sanitize(str(f),check=True,capture_output=True)
            if f.suffix=='.woff2':
                assert b64encode(f.read_bytes()).decode() in html
            if f.suffix=='.ttc':
                fonts=TTCollection(f,recalcTimestamp=False).fonts
                assert len(fonts)==2
            else:
                fonts=[TTFont(f,recalcTimestamp=False)]
            for font in fonts:
                validate_glyphs(font,designs[font['name'].getDebugName(17)])
    with ZipFile(ROOT/'BaukunstWien-Sources.zip') as z:
        assert not z.testzip()
        assert z.read(FAMILY+' Sources/OFL.txt')==(ROOT/'OFL.txt').read_bytes()
        for style in designs:
            info=plistlib.loads(z.read(f'{FAMILY} Sources/BaukunstWien-{style}.ufo/fontinfo.plist'))
            assert (info['copyright'],info['openTypeNameLicense'],info['openTypeNameLicenseURL'])==(COPYRIGHT,LICENSE,LICENSE_URL)
        assert sum(n.endswith('.glif') for n in z.namelist())==sum(len(d.glyphs) for d in designs.values())
    print('Both archives verified.')

if __name__=='__main__':
    main()
