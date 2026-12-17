#!/usr/bin/env python3
"""Skor tiap segmen SRT sebagai calon momen klip.

Aturan skor, semua dari teks segmen:
- pertanyaan (ada tanda tanya): +3
- angka atau persen: +2
- kata emosi atau penekanan (luar biasa, gagal, rahasia, gratis, wajib, jangan): +2
- kata ajakan atau rasa ingin tahu (kenapa, bagaimana, jawabannya, coba): +1
- segmen sangat pendek (di bawah 2 detik): -1, susah dipotong jadi klip utuh
- segmen sangat panjang (di atas 12 detik): -1, kemungkinan berisi jeda

Pakai: python3 score-moments.py transkrip.srt [batas-durasi-detik]
Keluaran: segmen terurut skor tertinggi, dengan cap waktu mulai dan akhir.
"""
import re
import sys

EMOSI = ["luar biasa", "gagal", "rahasia", "gratis", "wajib", "jangan",
         "mengejutkan", "terbukti", "paling"]
PENASARAN = ["kenapa", "bagaimana", "jawabannya", "coba", "ternyata",
             "pertama", "kedua"]


def ke_detik(ts):
    h, m, s = ts.split(":")
    s, ms = s.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def skor_segmen(teks):
    rendah = teks.lower()
    skor = 0
    alasan = []
    if "?" in teks:
        skor += 3
        alasan.append("pertanyaan +3")
    if re.search(r"\d", teks):
        skor += 2
        alasan.append("angka +2")
    emosi = [k for k in EMOSI if k in rendah]
    if emosi:
        skor += 2
        alasan.append("emosi (%s) +2" % ", ".join(emosi))
    penasaran = [k for k in PENASARAN if k in rendah]
    if penasaran:
        skor += 1
        alasan.append("rasa ingin tahu (%s) +1" % ", ".join(penasaran))
    return skor, alasan


def baca_srt(path):
    isi = open(path, encoding="utf-8").read().strip()
    segmen = []
    for blok in isi.split("\n\n"):
        baris = blok.strip().splitlines()
        if len(baris) < 3:
            continue
        mulai, akhir = baris[1].split(" --> ")
        teks = " ".join(baris[2:])
        segmen.append((ke_detik(mulai), ke_detik(akhir), teks))
    return segmen


def main():
    if len(sys.argv) < 2:
        print("Pakai: python3 score-moments.py transkrip.srt")
        sys.exit(1)
    hasil = []
    for mulai, akhir, teks in baca_srt(sys.argv[1]):
        skor, alasan = skor_segmen(teks)
        dur = akhir - mulai
        if dur < 2:
            skor -= 1
            alasan.append("terlalu pendek -1")
        if dur > 12:
            skor -= 1
            alasan.append("terlalu panjang -1")
        hasil.append((skor, mulai, akhir, teks, alasan))
    hasil.sort(key=lambda x: (-x[0], x[1]))
    for skor, mulai, akhir, teks, alasan in hasil:
        print("%d poin | %05.1f-%.1f | %s | %s" % (skor, mulai, akhir, teks, "; ".join(alasan) or "-"))


if __name__ == "__main__":
    main()
