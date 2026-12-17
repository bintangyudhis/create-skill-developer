"""Analisis penjualan contoh: baca CSV kotor, laporkan masalah, bersihkan, ringkas.

Jalankan dari root repo:

    python3 examples/analisis/analisis_penjualan.py

Keluaran: ringkasan di terminal, berkas bersih di examples/data/penjualan-bersih.csv,
dan grafik di examples/analisis/pendapatan-per-kategori.png.
"""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MASUK = os.path.join(ROOT, "examples", "data", "contoh-penjualan.csv")
KELUAR_CSV = os.path.join(ROOT, "examples", "data", "penjualan-bersih.csv")
KELUAR_GRAFIK = os.path.join(ROOT, "examples", "analisis", "pendapatan-per-kategori.png")


def main():
    df = pd.read_csv(MASUK, parse_dates=["tanggal"])
    print(f"Baris masuk: {len(df)}")

    hilang = df.isna().sum()
    for kolom in df.columns:
        if hilang[kolom] > 0:
            print(f"Nilai hilang di {kolom}: {int(hilang[kolom])}")

    duplikat = int(df.duplicated().sum())
    print(f"Baris duplikat: {duplikat}")
    print(f"Nilai kategori mentah: {sorted(df['kategori'].dropna().unique().tolist())}")

    tidak_valid = int((df["jumlah"] <= 0).sum())
    print(f"Baris jumlah nol atau negatif: {tidak_valid}")

    bersih = df.dropna(subset=["jumlah", "harga_satuan"])
    bersih = bersih.drop_duplicates()
    bersih = bersih[bersih["jumlah"] > 0].copy()
    bersih["kategori"] = bersih["kategori"].str.strip().str.title()
    bersih["pendapatan"] = bersih["jumlah"] * bersih["harga_satuan"]
    print(f"Baris bersih: {len(bersih)}")

    per_kategori = bersih.groupby("kategori")["pendapatan"].sum().sort_values(ascending=False)
    per_toko = bersih.groupby("toko")["pendapatan"].sum().sort_values(ascending=False)
    print(f"Total pendapatan: Rp{int(bersih['pendapatan'].sum()):,}")
    for kategori, nilai in per_kategori.items():
        print(f"Pendapatan {kategori}: Rp{int(nilai):,}")
    for toko, nilai in per_toko.items():
        print(f"Pendapatan {toko}: Rp{int(nilai):,}")

    bersih.to_csv(KELUAR_CSV, index=False)
    print(f"Disimpan: {KELUAR_CSV}")

    fig, ax = plt.subplots()
    per_kategori.plot(kind="bar", ax=ax)
    ax.set_title("Pendapatan per kategori")
    ax.set_ylabel("Rupiah")
    fig.tight_layout()
    fig.savefig(KELUAR_GRAFIK)
    print(f"Disimpan: {KELUAR_GRAFIK}")


if __name__ == "__main__":
    main()
