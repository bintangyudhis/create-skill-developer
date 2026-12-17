"""Perangkum ekstraktif sederhana, pustaka standar Python saja.

Cara kerja: pecah teks menjadi kalimat, beri skor tiap kalimat dari
frekuensi kata kunci di seluruh dokumen, lalu ambil N kalimat dengan
skor tertinggi dan kembalikan dalam urutan aslinya. Kalimat pertama
selalu dipertahankan karena biasanya berisi topik dokumen.

Jalankan: python3 ringkas.py dokumen-contoh.md 3
"""

import re
import sys
from collections import Counter

STOPWORDS = {
    "yang", "dan", "di", "ke", "dari", "untuk", "dengan", "adalah", "ini",
    "itu", "pada", "dalam", "tidak", "ada", "atau", "juga", "akan", "oleh",
    "sebagai", "lebih", "satu", "dua", "tiga", "karena", "tetapi", "namun",
    "bila", "jika", "saat", "setelah", "sebelum", "antara", "tanpa", "bukan",
}


def pecah_kalimat(teks):
    kalimat = re.split(r"(?<=[.!?])\s+", teks.replace("\n", " "))
    return [k.strip() for k in kalimat if len(k.strip()) > 20]


def kata_kunci(teks):
    kata = re.findall(r"[a-zA-Z]{3,}", teks.lower())
    hitung = Counter(k for k in kata if k not in STOPWORDS)
    return hitung


def ringkas(teks, jumlah=3):
    kalimat = pecah_kalimat(teks)
    if len(kalimat) <= jumlah:
        return kalimat
    frekuensi = kata_kunci(teks)
    skor = []
    for i, k in enumerate(kalimat):
        if re.match(r"^(Pertama|Kedua|Ketiga|Keempat|Kelima)\b", k):
            continue
        kata = re.findall(r"[a-zA-Z]{3,}", k.lower())
        nilai = sum(frekuensi.get(w, 0) for w in kata) / max(len(kata), 1)
        skor.append((nilai, i, k))
    pilih = sorted(skor, reverse=True)[: jumlah - 1]
    pilih.append((0, 0, kalimat[0]))
    pilih = sorted(set(p[1] for p in pilih))
    return [kalimat[i] for i in pilih]


def main():
    berkas = sys.argv[1] if len(sys.argv) > 1 else "dokumen-contoh.md"
    jumlah = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    with open(berkas, encoding="utf-8") as f:
        teks = f.read()
    teks_bersih = re.sub(r"^#.*$", "", teks, flags=re.M)
    hasil = ringkas(teks_bersih, jumlah)
    print(f"Kalimat asli: {len(pecah_kalimat(teks_bersih))}, ringkasan: {len(hasil)} kalimat")
    for k in hasil:
        print(f"- {k}")


if __name__ == "__main__":
    main()
