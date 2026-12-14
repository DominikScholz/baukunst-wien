"""Bundle the two styles, a double-clickable collection, and an offline specimen."""
from pathlib import Path
from base64 import b64encode
from fontTools.ttLib import TTCollection,TTFont
from zipfile import ZipFile,ZIP_DEFLATED
from build import OUT,ROOT,FAMILY
SOURCE=Path(__file__).parent

def make_collection():
    collection=TTCollection()
    collection.fonts=[TTFont(OUT/'TrueType'/f'BaukunstWien-{sty}.ttf',recalcTimestamp=False)
                      for sty in ('Regular','Light')]
    collection.save(ROOT/'BaukunstWien.ttc')

def make_specimen():
    page=(SOURCE/'specimen.html').read_text()
    for style in ('Regular','Light'):
        web=OUT/'Web'/f'BaukunstWien-{style}.woff2'
        page=page.replace(style.upper()+'_DATA',b64encode(web.read_bytes()).decode())
    (OUT/'Try Baukunst Wien.html').write_text(page)

def archive(target,files):
    with ZipFile(target,'w',compression=ZIP_DEFLATED,compresslevel=9) as z:
        for local,name in files:
            z.write(local,name)
    with ZipFile(target) as z:
        assert not z.testzip()
        print(target.name,len(z.namelist()),'files',target.stat().st_size,'bytes')

def package():
    make_collection()
    make_specimen()
    (OUT/'Read me.txt').write_bytes((SOURCE/'Readme.txt').read_bytes())
    (OUT/'OFL.txt').write_bytes((ROOT/'OFL.txt').read_bytes())
    (OUT/'Web'/'BaukunstWien.css').write_bytes((SOURCE/'BaukunstWien.css').read_bytes())
    files=[(f,f.relative_to(ROOT)) for f in sorted(OUT.rglob('*')) if f.is_file() and not f.name.startswith('.')]
    files.append((ROOT/'BaukunstWien.ttc',Path(FAMILY)/'BaukunstWien.ttc'))
    archive(ROOT/'BaukunstWien.zip',files)
    base=ROOT/'Editable'
    if (base/'BaukunstWien-Regular.ufo').exists():
        folder=Path(FAMILY+' Sources')
        files=[(f,folder/f.relative_to(base)) for f in sorted(base.rglob('*')) if f.is_file() and not f.name.startswith('.')]
        files.append((SOURCE/'Editable.txt',folder/'Read me.txt'))
        files.append((ROOT/'OFL.txt',folder/'OFL.txt'))
        archive(ROOT/'BaukunstWien-Sources.zip',files)

if __name__=='__main__':
    package()
