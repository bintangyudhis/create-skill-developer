"""Periksa struktur dokumen teknis Markdown.

Yang diperiksa: penomoran bab berurutan, penomoran subbab mengikuti
babnya, tiap rujukan Gambar dan Tabel punya caption, dan tiap caption
punya rujukan di teks. Rujukan "Bab 1" juga diperiksa terhadap bab
yang ada.

Jalankan: python3 periksa-struktur.py dokumen-contoh.md
"""

import re
import sys


def main():
    berkas = sys.argv[1] if len(sys.argv) > 1 else "dokumen-contoh.md"
    with open(berkas, encoding="utf-8") as f:
        teks = f.read()
    masalah = 0

    bab = re.findall(r"^# (\d+)\. ", teks, flags=re.M)
    nomor_bab = [int(n) for n in bab]
    if nomor_bab != list(range(1, len(nomor_bab) + 1)):
        print(f"BAB: penomoran tidak berurutan: {nomor_bab}")
        masalah += 1
    else:
        print(f"Bab: {len(nomor_bab)} bab, penomoran berurutan.")

    subbab = re.findall(r"^## (\d+)\.(\d+) ", teks, flags=re.M)
    for b, s in subbab:
        if int(b) not in nomor_bab:
            print(f"SUBBAB: {b}.{s} merujuk bab {b} yang tidak ada.")
            masalah += 1
    print(f"Subbab: {len(subbab)} subbab diperiksa.")

    caption_gambar = set(re.findall(r"^Gambar (\d+)\. ", teks, flags=re.M))
    rujuk_gambar = set(re.findall(r"Gambar (\d+)", teks))
    for n in rujuk_gambar - caption_gambar:
        print(f"GAMBAR: rujukan Gambar {n} tidak punya caption.")
        masalah += 1
    for n in caption_gambar - rujuk_gambar:
        print(f"GAMBAR: caption Gambar {n} tidak pernah dirujuk di teks.")
        masalah += 1

    caption_tabel = set(re.findall(r"^Tabel (\d+)\. ", teks, flags=re.M))
    rujuk_tabel = set(re.findall(r"Tabel (\d+)", teks))
    for n in rujuk_tabel - caption_tabel:
        print(f"TABEL: rujukan Tabel {n} tidak punya caption.")
        masalah += 1
    for n in caption_tabel - rujuk_tabel:
        print(f"TABEL: caption Tabel {n} tidak pernah dirujuk di teks.")
        masalah += 1

    rujuk_bab = set(re.findall(r"Bab (\d+)", teks))
    for n in rujuk_bab:
        if int(n) not in nomor_bab:
            print(f"BAB: rujukan Bab {n} tidak ada.")
            masalah += 1

    if masalah == 0:
        print("Lolos: struktur dokumen konsisten.")
    else:
        print(f"Total masalah: {masalah}")
    return 1 if masalah else 0


if __name__ == "__main__":
    sys.exit(main())
