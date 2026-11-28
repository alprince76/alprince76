"""
Ambil contribution calendar publik dari GitHub (tanpa token) -> data/contributions.json

    python scripts/fetch_contributions.py           # data asli
    python scripts/fetch_contributions.py --demo    # data contoh (buat preview offline)
"""
import json
import random
import sys
from collections import OrderedDict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import config  # noqa: E402

OUT = ROOT / "data" / "contributions.json"


def fetch_real(username):
    import requests
    from bs4 import BeautifulSoup

    url = f"https://github.com/users/{username}/contributions"
    r = requests.get(url, headers={"User-Agent": "profile-readme-bot"}, timeout=30)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    # tooltip berisi teks "N contributions on ..." dan menunjuk ke cell lewat atribut for=
    tips = {}
    for tip in soup.select("tool-tip"):
        txt = tip.get_text(" ", strip=True)
        first = txt.split(" ")[0]
        tips[tip.get("for")] = 0 if first.lower() == "no" else int(first.replace(",", "")) if first.replace(",", "").isdigit() else 0

    days = []
    for cell in soup.select("td.ContributionCalendar-day[data-date]"):
        d = cell["data-date"]
        level = int(cell.get("data-level", 0))
        count = tips.get(cell.get("id"), 0)
        days.append({"date": d, "count": count, "level": level})
    if not days:
        raise RuntimeError("Tidak ada data. Cek GITHUB_USERNAME di scripts/config.py")
    days.sort(key=lambda x: x["date"])
    return days


def fake_days():
    random.seed(29)
    end = date.today()
    start = end - timedelta(days=364)
    start -= timedelta(days=(start.weekday() + 1) % 7)  # mulai hari Minggu
    days, d = [], start
    while d <= end:
        weekday_boost = 1.0 if d.weekday() < 5 else 0.45
        month_wave = 0.6 + 0.5 * ((d.month * 7) % 5) / 4
        p = random.random()
        c = 0 if p < 0.2 else int(random.expovariate(1 / (6 * weekday_boost * month_wave)))
        days.append({"date": d.isoformat(), "count": c, "level": 0})
        d += timedelta(days=1)
    for x in days:
        c = x["count"]
        x["level"] = 0 if c == 0 else 1 if c < 3 else 2 if c < 7 else 3 if c < 12 else 4
    return days


def derive(days):
    total = sum(d["count"] for d in days)
    active = sum(1 for d in days if d["count"] > 0)

    longest = run = 0
    for d in days:
        run = run + 1 if d["count"] > 0 else 0
        longest = max(longest, run)

    current = 0
    rev = list(reversed(days))
    if rev and rev[0]["count"] == 0:  # hari ini belum commit -> jangan putus streak
        rev = rev[1:]
    for d in rev:
        if d["count"] > 0:
            current += 1
        else:
            break

    best = max(days, key=lambda x: x["count"])
    months = OrderedDict()
    for d in days:
        k = d["date"][:7]
        months[k] = months.get(k, 0) + d["count"]
    months = OrderedDict(list(months.items())[-12:])

    return {
        "total": total,
        "active_days": active,
        "total_days": len(days),
        "current_streak": current,
        "longest_streak": longest,
        "best_day": best,
        "monthly": months,
    }


def main():
    demo = "--demo" in sys.argv
    if demo:
        days = fake_days()
    else:
        days = fetch_real(config.GITHUB_USERNAME)
    data = {"username": config.GITHUB_USERNAME, "demo": demo,
            "generated": date.today().isoformat(), "days": days, "stats": derive(days)}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1))
    s = data["stats"]
    print(f"{'DEMO ' if demo else ''}{s['total']} contributions, {s['active_days']} active days -> {OUT}")


if __name__ == "__main__":
    main()
