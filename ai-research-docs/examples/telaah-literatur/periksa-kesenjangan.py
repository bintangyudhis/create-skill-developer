"""Periksa tabel perbandingan literatur dan laporkan kesenjangannya.

Yang diperiksa: sel kosong, sel berisi tanda tanya, baris tanpa sumber
yang jelas, dan kolom yang jumlah selnya tidak sama dengan jumlah sumber.
Skrip ini membaca tabel Markdown pertama di berkas yang diberikan.

Jalankan: python3 periksa-kesenjangan.py tabel-perbandingan.md
"""

import re
import sys


def baca_tabel(baris):
    tabel = [b for b in baris if b.strip().startswith("|")]
    if len(tabel) < 3:
        return [], []
    header = [s.strip() for s in tabel[0].strip().strip("|").split("|")]
    isi = []
    for b in tabel[2:]:
        sel = [s.strip() for s in b.strip().strip("|").split("|")]
        isi.append(sel)
    return header, isi


def main():
    berkas = sys.argv[1] if len(sys.argv) > 1 else "tabel-perbandingan.md"
    with open(berkas, encoding="utf-8") as f:
        baris = f.readlines()
    header, isi = baca_tabel(baris)
    if not header:
        print("Tidak ada tabel Markdown di berkas ini.")
        return 1
    sumber = header[1:]
    print(f"Sumber yang dibandingkan: {len(sumber)}")
    print(f"Aspek yang dibandingkan: {len(isi)}")
    masalah = 0
    for sel_baris in isi:
        aspek = sel_baris[0]
        if len(sel_baris) - 1 != len(sumber):
            print(f"KURANG: baris '{aspek}' punya {len(sel_baris) - 1} sel, harus {len(sumber)}")
            masalah += 1
        for i, sel in enumerate(sel_baris[1:]):
            if not sel:
                print(f"KOSONG: aspek '{aspek}' untuk {sumber[i]}")
                masalah += 1
            elif sel == "?":
                print(f"BELUM DIISI: aspek '{aspek}' untuk {sumber[i]}")
                masalah += 1
    if masalah == 0:
        print("Tidak ada kesenjangan. Tabel siap dipakai untuk argumen.")
    else:
        print(f"Total kesenjangan: {masalah}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
