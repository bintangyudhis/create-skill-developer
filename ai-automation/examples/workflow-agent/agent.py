"""Agen contoh: rencana, alat, verifikasi, laporan.

Agen membaca tugas.txt, memakai alat baca_berkas dan jumlahkan,
lalu memverifikasi total dengan penjumlahan ulang yang independen
sebelum menulis laporan. Tanpa panggilan model.

Pemakaian:
  python3 agent.py
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).parent


def baca_berkas(nama):
    return (HERE / nama).read_text(encoding="utf-8")


def jumlahkan(teks):
    angka = [int(n) for n in re.findall(r"(\d+)", teks)]
    return angka, sum(angka)


def main():
    rencana = baca_berkas("tugas.txt")
    print("Rencana:")
    print(rencana.strip())
    teks = baca_berkas("data-penjualan.txt")
    angka, total = jumlahkan(teks)
    print(f"Langkah 2: angka {angka}, total {total}")
    total_ulang = 0
    for n in angka:
        total_ulang += n
    if total_ulang != total:
        print(f"GAGAL verifikasi: {total} lawan {total_ulang}")
        return 1
    print(f"Langkah 3: verifikasi lolos, total ulang {total_ulang}")
    laporan = f"Laporan penjualan kopi\nTotal: Rp{total}\nItem: {len(angka)}\n"
    (HERE / "laporan.txt").write_text(laporan, encoding="utf-8")
    print("Langkah 4: laporan ditulis ke laporan.txt")
    print(laporan.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
