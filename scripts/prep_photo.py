"""
Siapkan foto untuk ASCII portrait (sekali saja per foto, jalankan di laptop):
    pip install rembg opencv-python pillow numpy
    python scripts/prep_photo.py foto-kemal.jpg

Output: assets/photo-prepped.png  -> lalu jalankan python scripts/make_static.py
Tips: foto setengah badan, muka menghadap kamera, cahaya dari samping.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from rembg import new_session, remove

ROOT = Path(__file__).resolve().parent.parent


def main(src):
    img = Image.open(src).convert("RGBA")
    # model kecil (~43 MB); default rembg bisa ~1 GB
    cut = remove(img, session=new_session("silueta"))      # 1. hapus background
    white = Image.new("RGBA", cut.size, (255, 255, 255, 255))
    comp = Image.alpha_composite(white, cut).convert("L")  # 2. tempel di atas putih
    arr = np.array(comp)
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
    arr = clahe.apply(arr)                                 # 3. naikkan kontras lokal
    alpha = np.array(cut.split()[-1])
    arr[alpha < 30] = 255                                  # background tetap putih bersih
    bbox = Image.fromarray(alpha).getbbox()
    out = Image.fromarray(arr).crop(bbox) if bbox else Image.fromarray(arr)
    dst = ROOT / "assets" / "photo-prepped.png"
    dst.parent.mkdir(exist_ok=True)
    out.save(dst)
    print("wrote", dst)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("pakai: python scripts/prep_photo.py foto.jpg")
    main(sys.argv[1])
