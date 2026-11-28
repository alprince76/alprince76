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
    "lalu cerita prosesnya biar orang lain bisa ikut tumbuh.",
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
HEAT = ["#DDD9D0", "#B7DDD6", "#7CC3B6", "#2E9C8F", "#0B7A75", "#06403D"]

HEATMAP_TITLE = ("Every day,", "one commit closer")   # bagian kedua miring + warna accent

# ---------- 3 kartu impact ----------
# (label, angka besar, deskripsi pendek, warna latar, warna teks)
IMPACT_CARDS = [
    ("SHIP", "22.000+ users",
     "ARALIA, aplikasi presensi BUMN di 10.000 unit kerja. Server down hari ke-2, kita fix pakai caching.",
     "#0B7A75", "#FFFFFF"),
    ("REVAMP", "Millions of users",
     "Handle revamp PDDIKTI, platform data pendidikan tinggi nasional yang dipakai jutaan user.",
     "#E4572E", "#FFFFFF"),
    ("AI-ASSISTED", "+35% faster",
     "Produktivitas tim naik pakai AI-assisted development. Klien dari SG, Mesir, Australia.",
     "#F2C14E", "#151515"),
]

# ---------- Project yang lagi dikerjain ----------
# (nama, deskripsi 2 baris, tag, warna dot)
PROJECTS = [
    ("kalkulator-hpp-umkm",
     ["Hitung HPP & harga jual untuk UMKM.", "Dibangun in public, gratis dipakai."],
     "#BuildInPublic · AI", "#0B7A75"),
    ("catatan-pm",
     ["Product knowledge dibahas pakai", "bahasa sehari-hari di Threads."],
     "#CatatanPM · Writing", "#E4572E"),
    ("bedah-app",
     ["Gimana sebuah aplikasi dapet duit", "dan tumbuh, dibedah satu-satu."],
     "#BedahApp · Research", "#C99A1E"),
]

# ---------- Footer links (dipakai di README) ----------
LINKS = [
    ("threads", "https://www.threads.net/@username"),
    ("linkedin", "https://www.linkedin.com/in/username"),
    ("email", "mailto:you@example.com"),
]
