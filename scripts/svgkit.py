"""Helper kecil untuk bikin SVG (font stack aman untuk GitHub, escape teks, frame panel)."""
from xml.sax.saxutils import escape

import config

W = 840  # semua panel lebarnya sama supaya rata di README

SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,Georgia,'DejaVu Serif',serif"
SANS = "-apple-system,'Segoe UI',Inter,Helvetica,Arial,'DejaVu Sans',sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"

STATIC = False  # build_all.py men-set True untuk preview PNG (tanpa animasi)


def esc(s):
    return escape(str(s))


def fmt(n):
    return f"{n:,}"  # English format: 9,376


def svg(h, body, css="", w=W, bg=None, border="#DAD6CD"):
    anim = "" if STATIC else css
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<style>
  .serif{{font-family:{SERIF}}} .sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
  {anim}
</style>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14" fill="{bg or config.BG}" stroke="{border}"/>
{body}
</svg>
"""


def label(x, y, text, color=None, anchor="start"):
    return (f'<text x="{x}" y="{y}" class="mono" font-size="10.5" letter-spacing="1.6" '
            f'fill="{color or config.MUTED}" text-anchor="{anchor}">{esc(text)}</text>')
