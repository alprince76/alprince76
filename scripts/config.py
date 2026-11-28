"""
SEMUA data personal ada di file ini. Edit di sini saja, lalu jalankan:
    python scripts/build_all.py
"""

# ⚠️ GANTI dengan username GitHub lu (huruf persis sama)
GITHUB_USERNAME = "alprince76"

# ---------- Identitas (hero) ----------
FIRST_NAME = "Kemal"
LAST_NAME = "Aziz"
EYEBROW = "PRODUCT MANAGER & IT CONSULTANT · SAGARA"
TAGLINE = [
    "I turn messy business problems into products people use,",
    "and share the process so others can grow too.",
]
WEBSITE_LABEL = "kemaldon.framer.website  ↗"

# ---------- Warna brand ----------
# "Sagara" = samudra → palet ocean/teal
ACCENT = "#0B7A75"        # teal tua
ACCENT_SOFT = "#5FB3A8"
BG = "#F3F1EC"            # kertas off-white (editorial)
PANEL = "#EAE7E0"
INK = "#151515"
MUTED = "#6B6862"

# Heatmap pakai panel gelap biar kotaknya kontras (makin banyak kontribusi, makin terang)
HEAT_BG = "#0D1117"
HEAT_BORDER = "#30363D"
HEAT_TEXT = "#F3F1EC"
HEAT_MUTED = "#9DA7B1"
HEAT_ACCENT = "#2DD4BF"
HEAT = ["#262C34", "#158F80", "#1DB5A0", "#2DD4BF", "#7BF1DE", "#CFFFF5"]

HEATMAP_TITLE = ("Ship small,", "ship often")   # bagian kedua miring + warna accent

# ---------- 3 kartu impact ----------
# (label, angka besar, deskripsi pendek, warna latar, warna teks)
IMPACT_CARDS = [
    ("SHIP", "22,000+ users",
     "ARALIA, an attendance app for state-owned enterprises across 10,000 work units. Survived a day-2 outage with caching.",
     "#0B7A75", "#FFFFFF"),
    ("REVAMP", "Millions of users",
     "Led the revamp of PDDIKTI, Indonesia's national higher-education data platform.",
     "#E4572E", "#FFFFFF"),
    ("AI-ASSISTED", "+35% faster",
     "Boosted team productivity with AI-assisted development, from idea to shipped product.",
     "#F2C14E", "#151515"),
]

# ---------- Project yang lagi dikerjain ----------
# (nama, deskripsi 2 baris, tag, warna dot)
PROJECTS = [
    ("aralia",
     ["Attendance app for SOEs,", "22,000+ users, 10,000 units."],
     "#Product · Enterprise", "#0B7A75"),
    ("pddikti",
     ["Revamped the national", "higher-education data platform."],
     "#Revamp · GovTech", "#E4572E"),
    ("sportgather",
     ["Find people to play sports", "with, near you."],
     "#SideProject · Sport", "#C99A1E"),
    ("dolan",
     ["Plan your trips,", "from idea to itinerary."],
     "#SideProject · Travel", "#5B6CC9"),
]

# ---------- Footer links (dipakai di README) ----------
LINKS = [
    ("threads", "https://www.threads.com/@kemaldon"),
    ("linkedin", "https://www.linkedin.com/in/kemaldon/"),
    ("website", "https://kemaldon.framer.website/"),
]
