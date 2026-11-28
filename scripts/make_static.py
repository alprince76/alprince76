"""
Bikin SVG yang jarang berubah: hero.svg, impact.svg, projects.svg
Jalankan ulang kalau ganti foto / data di config.py.

Portrait: kalau ada assets/photo-prepped.png (hasil prep_photo.py) dipakai untuk ASCII
portrait. Kalau belum ada, fallback ke monogram inisial.
"""
import sys
import textwrap
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import config  # noqa: E402
import svgkit as K  # noqa: E402
from svgkit import esc, label  # noqa: E402

RAMP = " .:-=+*#%@"  # terang (jarang) -> gelap (padat)
COLS, ROWS = 92, 52
FONT_SIZE, LINE_H = 5.2, 5.2
ART_W = 280                 # lebar potret di SVG; tingginya ROWS * LINE_H
PHOTO_ZOOM = 0.76           # lebar crop relatif ke lebar foto; makin kecil = wajah makin besar
PHOTO_GAMMA = 0.85          # < 1 = midtone (kulit) lebih terang
PHOTO_CONTRAST = 1.35       # > 1 = beda rambut / kulit / jas lebih tegas


def portrait_image():
    p = ROOT / "assets" / "photo-prepped.png"
    if p.exists():
        return Image.open(p).convert("L")
    # fallback: monogram inisial
    img = Image.new("L", (640, 680), 255)
    d = ImageDraw.Draw(img)
    initials = config.FIRST_NAME[0] + config.LAST_NAME[0]
    font = None
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
              "/Library/Fonts/Georgia Bold.ttf", "C:/Windows/Fonts/georgiab.ttf"]:
        if Path(f).exists():
            font = ImageFont.truetype(f, 380)
            break
    font = font or ImageFont.load_default()
    box = d.textbbox((0, 0), initials, font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    d.text(((640 - tw) / 2 - box[0], (680 - th) / 2 - box[1]), initials, fill=10, font=font)
    return img


def head_crop(img, aspect):
    """Crop dari atas, dipusatkan ke kepala, dengan rasio sama seperti area potret."""
    a = np.asarray(img)
    ys, xs = np.nonzero(a < 250)
    top, height = ys.min(), ys.max() - ys.min()
    cx = np.median(xs[ys < top + height * 0.3])   # tengah kepala
    w = img.width * PHOTO_ZOOM
    h = w / aspect
    left = int(round(cx - w / 2))
    upper = int(round(top - h * 0.02))
    canvas = Image.new("L", (int(round(w)), int(round(h))), 255)
    canvas.paste(img, (-left, -upper))
    return canvas


def ascii_rows():
    img = portrait_image()
    aspect = ART_W / (ROWS * LINE_H)
    is_photo = (ROOT / "assets" / "photo-prepped.png").exists()
    if is_photo:
        img = head_crop(img, aspect).filter(ImageFilter.UnsharpMask(radius=6, percent=90))
        img = img.resize((COLS, ROWS), Image.LANCZOS)
    else:
        img = ImageOps.fit(img, (int(640), int(640 / aspect))).resize((COLS, ROWS), Image.LANCZOS)
    a = np.asarray(img, dtype=float) / 255.0
    if is_photo:
        a = np.clip((a ** PHOTO_GAMMA - 0.5) * PHOTO_CONTRAST + 0.5, 0, 1)
    idx = ((1 - a) * (len(RAMP) - 1)).round().astype(int)
    return ["".join(RAMP[i] for i in row) for row in idx]


def hero():
    out = []
    x0 = 38
    out.append(f'<circle cx="{x0 + 4}" cy="41" r="4" fill="{config.ACCENT}"/>')
    out.append(label(x0 + 16, 45, config.EYEBROW))
    out.append(f'<text class="f" style="animation-delay:.1s" x="{x0 - 3}" y="128" font-size="74" '
               f'fill="{config.INK}" font-family="{K.SERIF}">{esc(config.FIRST_NAME)}</text>')
    out.append(f'<text class="f" style="animation-delay:.25s" x="{x0 - 3}" y="200" font-size="74" font-style="italic" '
               f'fill="{config.ACCENT}" font-family="{K.SERIF}">{esc(config.LAST_NAME)}</text>')
    for i, line in enumerate(config.TAGLINE):
        out.append(f'<text class="f" style="animation-delay:{.45 + i * .1:.2f}s" x="{x0}" y="{240 + i * 20}" '
                   f'font-family="{K.SANS}" font-size="14" fill="#3A3833">{esc(line)}</text>')
    out.append(f'<text class="f" style="animation-delay:.7s" x="{x0}" y="{240 + len(config.TAGLINE) * 20 + 18}" '
               f'font-family="{K.MONO}" font-size="11.5" fill="{config.MUTED}" text-decoration="underline">'
               f'{esc(config.WEBSITE_LABEL)}</text>')

    # ASCII portrait, diketik baris per baris
    rows = ascii_rows()
    px, py = 510, 28
    for i, row in enumerate(rows):
        if not row.strip():
            continue
        out.append(f'<text class="row" style="animation-delay:{.3 + i * .03:.3f}s" x="{px}" y="{py + i * LINE_H:.1f}" '
                   f'font-family="{K.MONO}" font-size="{FONT_SIZE}" font-weight="700" fill="#151515" '
                   f'textLength="{ART_W}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{esc(row)}</text>')

    css = """.f{opacity:0;animation:up .7s cubic-bezier(.2,.8,.2,1) forwards}
        @keyframes up{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
        .row{clip-path:inset(0 100% 0 0);animation:type .5s steps(24,end) forwards}
        @keyframes type{to{clip-path:inset(0 0 0 0)}}"""
    return K.svg(316, "\n".join(out), css)


def impact():
    out, gap = [], 12
    cw = (K.W - 2 * 20 - 2 * gap) / 3
    for i, (lab, big, desc, bg, fg) in enumerate(config.IMPACT_CARDS):
        x = 20 + i * (cw + gap)
        out.append(f'<g class="k" style="animation-delay:{i * .15:.2f}s">')
        out.append(f'<rect x="{x:.1f}" y="20" width="{cw:.1f}" height="168" rx="8" fill="{bg}"/>')
        out.append(label(x + 16, 44, lab, color=fg))
        out.append(f'<text x="{x + cw - 18:.1f}" y="45" font-family="{K.SANS}" font-size="14" fill="{fg}" text-anchor="end">→</text>')
        out.append(f'<text x="{x + 16:.1f}" y="92" font-family="{K.SERIF}" font-style="italic" font-size="31" fill="{fg}">{esc(big)}</text>')
        for j, ln in enumerate(textwrap.wrap(desc, 38)[:4]):
            out.append(f'<text x="{x + 16:.1f}" y="{120 + j * 16}" font-family="{K.SANS}" font-size="11.5" '
                       f'fill="{fg}" opacity=".92">{esc(ln)}</text>')
        out.append("</g>")
    css = """.k{opacity:0;animation:rise .6s cubic-bezier(.2,.8,.2,1) forwards}
        @keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}"""
    return K.svg(208, "\n".join(out), css)


def projects():
    out = [f'<text x="34" y="54" font-family="{K.SERIF}" font-size="28" fill="{config.INK}">What I\'m '
           f'<tspan font-style="italic" fill="{config.ACCENT}">building</tspan></text>']
    gap = 12
    n = len(config.PROJECTS)
    cw = (K.W - 2 * 24 - (n - 1) * gap) / n
    desc_size = 11 if n > 3 else 11.5
    for i, (name, lines, tag, dot) in enumerate(config.PROJECTS):
        x = 24 + i * (cw + gap)
        out.append(f'<g class="k" style="animation-delay:{.1 + i * .12:.2f}s">')
        out.append(f'<rect x="{x:.1f}" y="76" width="{cw:.1f}" height="118" rx="8" fill="#FFFFFF" stroke="#DEDAD2"/>')
        out.append(f'<circle cx="{x + 20:.1f}" cy="101" r="4" fill="{dot}"/>')
        out.append(f'<text x="{x + 32:.1f}" y="105" font-family="{K.MONO}" font-size="12.5" font-weight="700" '
                   f'fill="{config.INK}">{esc(name)}</text>')
        for j, ln in enumerate(lines[:2]):
            out.append(f'<text x="{x + 16:.1f}" y="{134 + j * 17}" font-family="{K.SANS}" font-size="{desc_size}" '
                       f'fill="#3A3833">{esc(ln)}</text>')
        out.append(f'<text x="{x + 16:.1f}" y="180" font-family="{K.MONO}" font-size="10" fill="{config.MUTED}">{esc(tag)}</text>')
        out.append("</g>")
    css = """.k{opacity:0;animation:rise .6s cubic-bezier(.2,.8,.2,1) forwards}
        @keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}"""
    return K.svg(214, "\n".join(out), css)


def main():
    (ROOT / "hero.svg").write_text(hero())
    (ROOT / "impact.svg").write_text(impact())
    (ROOT / "projects.svg").write_text(projects())
    print("wrote hero.svg, impact.svg, projects.svg")


if __name__ == "__main__":
    main()
