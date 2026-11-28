"""
data/contributions.json -> contrib-heatmap.svg + contrib-stats.svg
Dijalankan tiap hari oleh GitHub Actions.
"""
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import config  # noqa: E402
import svgkit as K  # noqa: E402
from svgkit import esc, fmt, label  # noqa: E402

MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def heatmap(data):
    days = data["days"][-371:]
    first = date.fromisoformat(days[0]["date"])
    lead = (first.weekday() + 1) % 7  # Minggu = 0
    cells = [None] * lead + days
    weeks = [cells[i:i + 7] for i in range(0, len(cells), 7)][-53:]

    x0, y0, cell, gap = 34, 92, 11.6, 3.0
    step = cell + gap
    out = []

    a, b = config.HEATMAP_TITLE
    out.append(f'<text x="{x0}" y="56" class="serif" font-size="31" fill="{config.HEAT_TEXT}">{esc(a)} '
               f'<tspan font-style="italic" fill="{config.HEAT_ACCENT}">{esc(b)}</tspan></text>')
    out.append(label(K.W - 34, 54, "REFRESHED DAILY", color=config.HEAT_MUTED, anchor="end"))

    last_month = None
    for wi, week in enumerate(weeks):
        for di, d in enumerate(week):
            if d is None:
                continue
            x, y = x0 + wi * step, y0 + di * step
            delay = (wi + di) * 0.022
            title = f"{d['count']} contributions · {d['date']}"
            out.append(f'<rect class="c" style="animation-delay:{delay:.3f}s" x="{x:.1f}" y="{y:.1f}" '
                       f'width="{cell}" height="{cell}" rx="2.6" fill="{config.HEAT[min(d["level"], 5)]}">'
                       f'<title>{title}</title></rect>')
            if di == 0:
                m = int(d["date"][5:7])
                if m != last_month and int(d["date"][8:]) <= 7:
                    out.append(f'<text x="{x:.1f}" y="{y0 + 7 * step + 12:.1f}" class="mono" font-size="10" '
                               f'fill="{config.HEAT_MUTED}">{MONTHS_EN[m - 1]}</text>')
                    last_month = m

    # legend
    ly = y0 + 7 * step + 26
    lx = K.W - 34 - 6 * 14 - 62
    out.append(f'<text x="{lx}" y="{ly + 8}" class="mono" font-size="10" fill="{config.HEAT_MUTED}">Less</text>')
    for i, c in enumerate(config.HEAT):
        out.append(f'<rect x="{lx + 30 + i * 14}" y="{ly}" width="10" height="10" rx="2" fill="{c}"/>')
    out.append(f'<text x="{lx + 30 + 6 * 14 + 4}" y="{ly + 8}" class="mono" font-size="10" fill="{config.HEAT_MUTED}">More</text>')

    css = """.c{transform-box:fill-box;transform-origin:center;opacity:0;
        animation:pop .45s cubic-bezier(.2,.8,.3,1.2) forwards}
        @keyframes pop{from{opacity:0;transform:translateY(-6px) scale(.4)}to{opacity:1;transform:none}}"""
    if K.STATIC:
        css = ""
    return K.svg(y0 + 7 * step + 56, "\n".join(out), css,
                 bg=config.HEAT_BG, border=config.HEAT_BORDER)


def stats(data):
    s = data["stats"]
    out = []
    x0 = 34
    out.append(label(x0, 44, "THE LAST 12 MONTHS ON GITHUB" + ("  ·  DEMO DATA" if data.get("demo") else "")))
    out.append(f'<text x="{x0}" y="96" class="serif" font-size="46" fill="{config.INK}">{fmt(s["total"])} '
               f'<tspan font-style="italic" font-size="40">contributions</tspan></text>')

    # bar chart bulanan
    months = list(s["monthly"].items())
    peak = max(v for _, v in months) or 1
    peak_i = max(range(len(months)), key=lambda i: months[i][1])
    cx, base, maxh, bw, bg = x0, 268, 128, 30, 12
    for i, (k, v) in enumerate(months):
        h = max(3, v / peak * maxh)
        x = cx + i * (bw + bg)
        is_now = i == len(months) - 1
        fill = config.ACCENT if i == peak_i else ("#C9C5BC" if is_now else config.INK)
        out.append(f'<rect class="b" style="animation-delay:{0.15 + i * 0.06:.2f}s" x="{x}" y="{base - h:.1f}" '
                   f'width="{bw}" height="{h:.1f}" rx="2" fill="{fill}"><title>{v} · {k}</title></rect>')
        if i == peak_i:
            out.append(f'<text x="{x + bw / 2}" y="{base - h - 8:.1f}" class="mono" font-size="10.5" '
                       f'fill="{config.ACCENT}" text-anchor="middle">{fmt(v)}</text>')
        m = int(k[5:7])
        out.append(f'<text x="{x + bw / 2}" y="{base + 16}" class="mono" font-size="10" fill="{config.MUTED}" '
                   f'text-anchor="middle">{MONTHS_EN[m - 1]}</text>')

    # kolom kanan
    rx = 560
    out.append(f'<line x1="{rx - 24}" y1="70" x2="{rx - 24}" y2="{base + 16}" stroke="#D6D2C8"/>')
    rows = [
        (f'{s["current_streak"]} days', "current streak, still going" if s["current_streak"] else "current streak, new one starts today"),
        (f'{s["active_days"]} / {s["total_days"]}', "days with a commit"),
        (f'{s["longest_streak"]} days', "longest streak"),
        (f'{s["best_day"]["count"]}', f'best day · {s["best_day"]["date"]}'),
    ]
    for i, (big, small) in enumerate(rows):
        y = 104 + i * 54
        out.append(f'<g class="r" style="animation-delay:{0.5 + i * 0.12:.2f}s">'
                   f'<text x="{rx}" y="{y}" class="serif" font-size="27" fill="{config.INK}">{esc(big)}</text>'
                   f'<text x="{rx}" y="{y + 18}" class="sans" font-size="11.5" fill="{config.MUTED}">{esc(small)}</text></g>')
        if i < len(rows) - 1:
            out.append(f'<line x1="{rx}" y1="{y + 32}" x2="{K.W - 34}" y2="{y + 32}" stroke="#DEDAD2"/>')

    css = """.b{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0);
        animation:grow .7s cubic-bezier(.2,.8,.2,1) forwards}
        @keyframes grow{to{transform:scaleY(1)}}
        .r{opacity:0;animation:fade .5s ease forwards}
        @keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"""
    return K.svg(base + 40, "\n".join(out), css)


def main():
    data = json.loads((ROOT / "data" / "contributions.json").read_text())
    (ROOT / "contrib-heatmap.svg").write_text(heatmap(data))
    (ROOT / "contrib-stats.svg").write_text(stats(data))
    print("wrote contrib-heatmap.svg, contrib-stats.svg")


if __name__ == "__main__":
    main()
