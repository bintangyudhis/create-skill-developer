#!/usr/bin/env python3
"""Periksa aset di satu folder. Laporkan format dan ukuran tiap berkas.

Peringatan diberikan untuk berkas di atas 200 KB, gambar raster yang
lebarnya di atas 2000 piksel, dan SVG tanpa viewBox. Keluar dengan kode 1
bila ada peringatan, kode 0 bila bersih.

Pemakaian: python3 cek-aset.py <folder>
"""

import sys
from pathlib import Path
import xml.etree.ElementTree as ET

BATAS_KB = 200
BATAS_LEBAR = 2000

EKSTENSI_RASTER = {".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif"}
EKSTENSI_VEKTOR = {".svg"}


def lebar_gambar(path):
    try:
        from PIL import Image
        with Image.open(path) as gambar:
            return gambar.width
    except Exception:
        return None


def periksa_svg(path):
    try:
        akar = ET.parse(path).getroot()
        return "viewBox" in akar.attrib
    except Exception:
        return False


def main():
    if len(sys.argv) != 2:
        print("Pemakaian: python3 cek-aset.py <folder>")
        return 2
    folder = Path(sys.argv[1])
    if not folder.is_dir():
        print("Folder tidak ditemukan:", folder)
        return 2
    peringatan = 0
    berkas = sorted(p for p in folder.rglob("*") if p.is_file())
    if not berkas:
        print("Folder kosong:", folder)
        return 0
    for path in berkas:
        ukuran_kb = path.stat().st_size / 1024
        catatan = []
        if ukuran_kb > BATAS_KB:
            catatan.append("di atas 200 KB")
            peringatan += 1
        if path.suffix.lower() in EKSTENSI_RASTER:
            lebar = lebar_gambar(path)
            if lebar is not None:
                if lebar > BATAS_LEBAR:
                    catatan.append("lebar %d px, di atas 2000 px" % lebar)
                    peringatan += 1
        if path.suffix.lower() in EKSTENSI_VEKTOR:
            if not periksa_svg(path):
                catatan.append("SVG tanpa viewBox atau rusak")
                peringatan += 1
        status = "PERINGATAN: " + ", ".join(catatan) if catatan else "OK"
        print("%s | %s | %.1f KB | %s" % (path, path.suffix.lower() or "tanpa ekstensi", ukuran_kb, status))
    print("---")
    print("Berkas: %d, peringatan: %d" % (len(berkas), peringatan))
    return 1 if peringatan else 0


if __name__ == "__main__":
    sys.exit(main())
