# Panduan pasang GitHub profile (±15 menit)

## 1. Edit data diri (wajib)
Buka `scripts/config.py`, ganti:
- `GITHUB_USERNAME` → username GitHub lu
- `WEBSITE_LABEL` → link utama (Threads/LinkedIn/website)
- Teks `TAGLINE`, `IMPACT_CARDS`, `PROJECTS` kalau mau diubah

Juga ganti 3 link di bagian bawah `README.md` (threads, linkedin, email).

## 2. Bikin repo spesial
Di GitHub, bikin repo **public** yang namanya **persis sama dengan username** lu
(misal username `kemalaziz` → repo `kemalaziz/kemalaziz`). README di repo ini
otomatis tampil di halaman profil.

## 3. Upload semua file
Paling gampang lewat browser: buka repo → **Add file → Upload files** → drag
semua isi folder ini (termasuk folder `.github`, `scripts`, `data`, `assets`). Commit.

Atau lewat terminal:
```bash
git clone https://github.com/USERNAME/USERNAME.git
# copy semua isi folder ini ke dalamnya
cd USERNAME
git add . && git commit -m "profile readme" && git push
```

## 4. Nyalakan data asli
Repo → tab **Actions** → pilih **Update profile art** → **Run workflow**.
Dalam ±1 menit grafik "DEMO DATA" berubah jadi kontribusi asli lu, dan
selanjutnya update otomatis tiap jam 06:17 WIB.

Kalau gagal push: **Settings → Actions → General → Workflow permissions →
Read and write permissions** → Save, lalu run ulang.

## 5. (Opsional) Pakai foto lu jadi ASCII portrait
Sekarang portrait-nya monogram "KA". Mau pakai foto?
```bash
pip install pillow numpy opencv-python rembg requests beautifulsoup4
python scripts/prep_photo.py foto-kemal.jpg
python scripts/make_static.py
```
Lalu upload ulang `hero.svg` dan `assets/photo-prepped.png`.
Foto terbaik: muka menghadap kamera, cahaya dari samping, background polos.

## Struktur file
| File | Isi | Update |
|---|---|---|
| `hero.svg` | Nama, role, ASCII portrait | Manual (`make_static.py`) |
| `contrib-heatmap.svg` | Kalender kontribusi 53 minggu | Otomatis harian |
| `contrib-stats.svg` | Total, bar bulanan, streak | Otomatis harian |
| `impact.svg` | 3 kartu angka (ARALIA, riset, AI) | Manual |
| `projects.svg` | What I'm building | Manual |

Tips biar heatmap-nya ramai: di **Settings → Public profile → Contributions**,
centang **Include private contributions on my profile**, jadi commit di repo
kantor/private juga kehitung (isinya tetap tersembunyi).
