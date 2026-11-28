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
WEBSITE_LABEL = "threads.net/@username  ↗"   # ganti ke link utama lu

# ---------- Warna brand ----------
# "Sagara" = samudra → palet ocean/teal
ACCENT = "#0B7A75"        # teal tua
ACCENT_SOFT = "#5FB3A8"
BG = "#F3F1EC"            # kertas off-white (editorial)
PANEL = "#EAE7E0"
INK = "#151515"
MUTED = "#6B6862"
HEAT = ["#E2DFD7", "#4FCBB5", "#22AD98", "#108A7E", "#0A6761", "#043D3A"]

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
    ("threads", "https://www.threads.net/@username"),
    ("linkedin", "https://www.linkedin.com/in/username"),
    ("email", "mailto:you@example.com"),
]
