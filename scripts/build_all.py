"""
Build semuanya sekaligus.
    python scripts/build_all.py            # data asli dari GitHub
    python scripts/build_all.py --demo     # data contoh (offline)
    python scripts/build_all.py --demo --preview   # + preview/*.png (butuh rsvg-convert)
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import fetch_contributions  # noqa: E402
import make_static  # noqa: E402
import render_contrib  # noqa: E402
import svgkit  # noqa: E402

FILES = ["hero.svg", "contrib-heatmap.svg", "contrib-stats.svg", "impact.svg", "projects.svg"]

if __name__ == "__main__":
    fetch_contributions.main()
    make_static.main()
    render_contrib.main()
    if "--preview" in sys.argv:
        svgkit.STATIC = True
        tmp = ROOT / "preview"
        tmp.mkdir(exist_ok=True)
        (tmp / "hero.svg").write_text(make_static.hero())
        (tmp / "impact.svg").write_text(make_static.impact())
        (tmp / "projects.svg").write_text(make_static.projects())
        import json
        data = json.loads((ROOT / "data" / "contributions.json").read_text())
        (tmp / "contrib-heatmap.svg").write_text(render_contrib.heatmap(data))
        (tmp / "contrib-stats.svg").write_text(render_contrib.stats(data))
        for f in FILES:
            subprocess.run(["rsvg-convert", "-z", "2", str(tmp / f), "-o", str(tmp / f.replace(".svg", ".png"))], check=True)
        print("preview PNGs in", tmp)
