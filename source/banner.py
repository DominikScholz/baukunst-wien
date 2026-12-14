"""Render the README specimen banner (specimen.png) from the compiled web fonts.

Each showcase line is measured with HarfBuzz and sized to fill its measure
exactly, then headless Chrome draws the page at 2x with the WOFF2 files
embedded inline. Run after build.py:

    .venv/bin/python -B source/banner.py
"""
from base64 import b64encode
from html import escape
from io import BytesIO
from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from build import OUT, ROOT, VERSION

CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
WIDTH,HEIGHT,SCALE=1200,720,2
MARGIN=56
MEASURE=WIDTH-2*MARGIN
GUTTER=64
COLUMN=(MEASURE-GUTTER)//2
WEIGHTS={'Regular':400,'Light':300}
FONTS={style:OUT/'Web'/f'BaukunstWien-{style}.woff2' for style in WEIGHTS}

def shaper(style):
    data=TTFont(FONTS[style])
    data.flavor=None
    buf=BytesIO()
    data.save(buf)
    return hb.Font(hb.Face(buf.getvalue()))

SHAPERS={style:shaper(style) for style in WEIGHTS}
GLYPHS=len(TTFont(FONTS['Regular']).getGlyphOrder())

def advance(text,style,**features):
    """Advance width of a line in font units (1000-unit em)."""
    buf=hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(SHAPERS[style],buf,features)
    return sum(p.x_advance for p in buf.glyph_positions)

def fit(width,style,*lines,limit=None):
    """Largest font size (CSS px, to 0.01) that sets every line within width."""
    size=width*1000/max(advance(line,style) for line in lines)
    size=int(size*100)/100
    return min(size,limit) if limit else size

def line(text,style,size,cls='',extra=''):
    return (f'<div class="set {cls}" style="font-weight:{WEIGHTS[style]};'
            f'font-size:{size}px;{extra}">{escape(text)}</div>')

HERO='ARCHITEKTUR'
LIGHT='OTTO WAGNER · HÜTTELDORF № 24'
UPPER=('ABCDEFGHIJKLM','NOPQRSTUVWXYZ')
EXTRA=('Ä Ö Ü ẞ Æ Œ Ø Å · 0123456789','& ! ? + × € £ № • — « »')
PROOF='WIENER WERKSTÄTTE'
CLOSING='DIE BAUKUNST UNSERER ZEIT'

def page():
    fonts=''.join(
        f'@font-face{{font-family:"Baukunst Wien";font-weight:{w};font-display:block;'
        f'src:url(data:font/woff2;base64,{b64encode(FONTS[s].read_bytes()).decode()}) format("woff2")}}'
        for s,w in WEIGHTS.items())
    hero=fit(MEASURE,'Regular',HERO)
    light=fit(MEASURE,'Light',LIGHT)
    upper=fit(COLUMN,'Regular',*UPPER,limit=46)
    extra=fit(COLUMN,'Light',*EXTRA,limit=27)
    otto=54
    proof=fit(COLUMN,'Regular',PROOF,limit=40)
    closing=fit(MEASURE-300,'Regular',CLOSING,limit=48)
    noise=("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E"
           "%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' "
           "stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .1 0 0 0 0 .09 0 0 0 0 .08 0 0 0 .55 0'/%3E"
           "%3C/filter%3E%3Crect width='240' height='240' filter='url(%23n)'/%3E%3C/svg%3E")
    return f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Baukunst Wien specimen</title><style>
{fonts}
:root{{--paper:#EFE7D8;--ink:#1B1816;--accent:#9B3A26;--rule:rgba(27,24,22,.16);
  --label:"SF Mono",ui-monospace,Menlo,monospace}}
*{{box-sizing:border-box;margin:0}}
html,body{{width:{WIDTH}px;height:{HEIGHT}px;overflow:hidden}}
body{{position:relative;color:var(--ink);background:
  radial-gradient(ellipse 70% 90% at 18% 8%,rgba(255,252,242,.55),transparent 70%),
  linear-gradient(104deg,#F2EBDD 0%,#EFE7D8 46%,#E8DFCD 100%);
  -webkit-font-smoothing:antialiased}}
body::before{{content:"";position:absolute;inset:0;background:url("{noise}");opacity:.16;
  mix-blend-mode:multiply;pointer-events:none}}
.set{{font-family:"Baukunst Wien";white-space:pre;line-height:1;font-kerning:normal;
  font-variant-ligatures:common-ligatures}}
.cap{{margin:-.175em 0 -.125em}}
.label{{font:500 10.5px/1 var(--label);letter-spacing:.14em;text-transform:uppercase;white-space:nowrap}}
.index{{color:var(--accent)}}
.muted{{color:rgba(27,24,22,.58)}}
header{{position:absolute;left:{MARGIN}px;right:{MARGIN}px;top:0;height:52px;
  display:grid;grid-template-columns:1fr auto 1fr;align-items:center;border-bottom:1px solid var(--rule)}}
header .r{{justify-self:end}}
header i{{font-style:normal;color:var(--accent);padding:0 .5em}}
.block{{position:absolute;left:{MARGIN}px;width:{MEASURE}px}}
.split{{position:absolute;left:{MARGIN}px;width:{MEASURE}px;display:grid;
  grid-template-columns:{COLUMN}px {COLUMN}px;column-gap:{GUTTER}px}}
.split::before{{content:"";position:absolute;left:{COLUMN+GUTTER//2}px;top:0;bottom:0;border-left:1px solid var(--rule)}}
.rule{{position:absolute;left:{MARGIN}px;width:{MEASURE}px;border-top:1px solid var(--rule)}}
.stack>*+*{{margin-top:var(--gap)}}
.pair{{display:flex;gap:56px;align-items:flex-end}}
.pair figure{{display:grid;gap:12px}}
.tag{{font:500 9.5px/1 var(--label);letter-spacing:.16em;color:rgba(27,24,22,.58)}}
.tag.on{{color:var(--accent)}}
.on-mark{{border-bottom:2px solid var(--accent);padding-bottom:6px}}
.off-mark{{border-bottom:1px solid var(--rule);padding-bottom:6px}}
footer{{position:absolute;left:0;right:0;bottom:0;height:128px;background:var(--ink);color:var(--paper);
  padding:0 {MARGIN}px;display:flex;align-items:center;justify-content:space-between}}
footer .label{{color:rgba(239,231,216,.62);text-align:right;line-height:1.7}}
footer .label b{{font-weight:500;color:#D9785F}}
</style></head><body>
<header>
  <div class="label">Baukunst Wien<i>·</i><span class="muted">Revival Display</span></div>
  <div class="label">Regular 400 <span class="muted">/</span> Light 300</div>
  <div class="label r">V{VERSION}<i>·</i>{GLYPHS} Glyphs<i>·</i>SIL OFL 1.1</div>
</header>

<div class="block" style="top:74px">
  <div class="label index">01 / Regular · 400</div>
  <div style="margin-top:24px">{line(HERO,'Regular',hero,'cap')}</div>
</div>
<div class="block" style="top:244px">
  <div class="label index">02 / Light · 300</div>
  <div style="margin-top:24px">{line(LIGHT,'Light',light,'cap')}</div>
</div>

<div class="rule" style="top:340px"></div>
<div class="split" style="top:341px;height:251px;padding-top:26px">
  <div class="stack" style="--gap:18px">
    <div class="label muted">Character Set · Latin Extended-A</div>
    <div class="stack" style="--gap:14px">{''.join(line(t,'Regular',upper,'cap') for t in UPPER)}</div>
    <div class="stack" style="--gap:14px;padding-top:20px">{''.join(line(t,'Light',extra,'cap') for t in EXTRA)}</div>
  </div>
  <div class="stack" style="--gap:18px">
    <div class="label muted">OpenType Features</div>
    <div class="pair">
      <figure><div class="on-mark">{line('OTTO','Regular',otto,'cap')}</div><figcaption class="tag on">LIGA ON</figcaption></figure>
      <figure><div class="off-mark">{line('OTTO','Regular',otto,'cap','font-variant-ligatures:no-common-ligatures;font-feature-settings:"liga" 0')}</div><figcaption class="tag">LIGA OFF</figcaption></figure>
    </div>
    <div class="stack" style="--gap:14px;padding-top:4px">
      {line(PROOF,'Regular',proof,'cap')}
      <div class="set cap" style="font-weight:300;font-size:27px">1914  ·  <span style="font-feature-settings:'frac' 1">23/48</span>  ·  ½ + ¼</div>
    </div>
  </div>
</div>

<footer>
  {line(CLOSING,'Regular',closing,'cap')}
  <div class="label">After Otto Wagner<br><b>Wien 1914</b></div>
</footer>
</body></html>'''

def render(target=ROOT/'specimen.png'):
    with TemporaryDirectory() as tmp:
        html=Path(tmp)/'specimen.html'
        html.write_text(page())
        subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',
                        '--no-default-browser-check','--font-render-hinting=none',
                        f'--user-data-dir={tmp}/profile',f'--window-size={WIDTH},{HEIGHT}',
                        f'--force-device-scale-factor={SCALE}','--virtual-time-budget=2000',
                        f'--screenshot={target}',html.as_uri()],
                       check=True,capture_output=True)
    print(target.name,target.stat().st_size,'bytes')

if __name__=='__main__':
    render()
