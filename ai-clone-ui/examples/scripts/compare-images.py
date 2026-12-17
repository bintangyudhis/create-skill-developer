#!/usr/bin/env python3
"""Bandingkan dua gambar PNG dan laporkan selisih piksel.

Pemakaian:
  python3 compare-images.py sebelum.png sesudah.png diff.png

Keluaran: ukuran gambar, jumlah piksel berbeda, persen selisih,
rata-rata selisih absolut per kanal, dan berkas diff dengan
piksel berbeda ditandai merah. Butuh Pillow.
"""

import sys
from PIL import Image, ImageChops


def main(argv):
    if len(argv) != 4:
        print("Pakai: compare-images.py <sebelum.png> <sesudah.png> <diff.png>")
        return 2
    before = Image.open(argv[1]).convert("RGB")
    after = Image.open(argv[2]).convert("RGB")
    if before.size != after.size:
        print(f"Ukuran beda: {before.size} lawan {after.size}, tidak bisa dibanding.")
        return 1
    diff = ImageChops.difference(before, after)
    width, height = before.size
    total = width * height
    gray = diff.convert("L")
    histogram = gray.histogram()
    changed = sum(histogram[1:])
    percent = changed / total * 100
    pixels = list(diff.getdata())
    mean_abs = sum(sum(p) for p in pixels) / (total * 3)
    mask = gray.point(lambda v: 255 if v > 0 else 0)
    red = Image.new("RGB", before.size, (255, 0, 0))
    out = Image.composite(red, before, mask)
    out.save(argv[3])
    print(f"Ukuran: {width}x{height}, total piksel: {total}")
    print(f"Piksel berbeda: {changed} ({percent:.2f} persen)")
    print(f"Rata-rata selisih absolut per kanal: {mean_abs:.2f}")
    print(f"Diff tersimpan: {argv[3]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
