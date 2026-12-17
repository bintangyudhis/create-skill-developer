---
name: analisis-data
description: "Membersihkan data kotor, eksplorasi awal, dan visualisasi dengan pandas, NumPy, Matplotlib, dan Seaborn. Pakai saat pengguna minta analisis CSV, laporan ringkasan data, grafik, atau perbaikan data yang berantakan. Hanya untuk data milik sendiri atau data publik berlisensi terbuka."
---

# Analisis Data

Sumber: `pandas-dev/pandas` (BSD-3-Clause, commit `ab75e0ff1c43`), `numpy/numpy` (BSD-3-Clause, commit `9e5bfaca7bdb`), `matplotlib/matplotlib` (lisensi PSF, commit `5a61a78b8cdb`), `mwaskom/seaborn` (BSD-3-Clause, commit `c1cb28783585`). Detail skor ada di `CURATION.md`.

## 1. Lihat data sebelum menghitung apa pun

Baca berkas, hitung baris dan kolom, lalu tampilkan lima baris pertama dan tipe tiap kolom. Jangan langsung menghitung rata-rata atau total sebelum tahu bentuk datanya.

```python
import pandas as pd

df = pd.read_csv("data.csv", parse_dates=["tanggal"])
print(df.shape)
print(df.dtypes)
print(df.head())
```

## 2. Periksa kualitas data

Empat hal yang selalu diperiksa: nilai hilang, baris duplikat, ejaan kategori yang tidak konsisten, dan angka yang mustahil seperti jumlah negatif atau harga nol.

Contoh dari repo ini, `examples/analisis/analisis_penjualan.py`, memakai dataset `examples/data/contoh-penjualan.csv` (30 baris, dibuat sendiri). Hasil nyata dari skrip itu:

- Baris masuk: 30
- Nilai hilang di jumlah: 1, nilai hilang di harga_satuan: 1
- Baris duplikat: 1
- Nilai kategori mentah: Elektronik, Minuman, elektronik, minuman
- Baris jumlah nol atau negatif: 1

## 3. Bersihkan dengan aturan yang tercatat

Tiap aturan bersih ditulis di kode dan alasannya jelas. Aturan di contoh repo ini:

- Buang baris yang jumlah atau harganya hilang, karena pendapatan tidak bisa dihitung tanpa keduanya.
- Buang baris duplikat penuh.
- Buang jumlah nol atau negatif.
- Samakan ejaan kategori dengan huruf kapital di awal, supaya Elektronik dan elektronik tidak dihitung sebagai dua kategori.

```python
bersih = df.dropna(subset=["jumlah", "harga_satuan"])
bersih = bersih.drop_duplicates()
bersih = bersih[bersih["jumlah"] > 0].copy()
bersih["kategori"] = bersih["kategori"].str.strip().str.title()
bersih["pendapatan"] = bersih["jumlah"] * bersih["harga_satuan"]
```

Hasil nyata: 26 baris bersih dari 30 baris masuk. Simpan hasil bersih ke berkas baru, jangan timpa berkas mentah. Berkas mentah adalah bukti, berkas bersih adalah hasil kerja.

## 4. Ringkas dengan groupby

Hitung total dan rata-rata per kelompok yang ditanya pengguna, bukan semua kelompok yang bisa dihitung. Contoh hasil nyata dari dataset repo ini:

- Total pendapatan: Rp12,581,000
- Pendapatan Elektronik: Rp6,457,000
- Pendapatan Minuman: Rp6,124,000
- Pendapatan Gaiden Pusat: Rp6,926,000
- Pendapatan Gaiden Cabang: Rp5,655,000

## 5. Visualisasi satu pesan per grafik

Satu grafik menjawab satu pertanyaan. Grafik di repo ini, `examples/analisis/pendapatan-per-kategori.png`, hanya menjawab pendapatan per kategori. Judul grafik memakai kata yang sama dengan pertanyaan pengguna, sumbu memakai satuan yang jelas.

```python
import matplotlib.pyplot as plt

per_kategori = bersih.groupby("kategori")["pendapatan"].sum()
fig, ax = plt.subplots()
per_kategori.plot(kind="bar", ax=ax)
ax.set_title("Pendapatan per kategori")
ax.set_ylabel("Rupiah")
fig.tight_layout()
fig.savefig("pendapatan-per-kategori.png")
```

Untuk grafik yang lebih rapi dengan sedikit kode, pakai Seaborn di atas Matplotlib. Aturan yang sama berlaku: satu pesan per grafik, label sumbu lengkap, dan jangan memakai grafik 3D untuk data yang sebenarnya dua dimensi.

## 6. Batas

- Jangan mengisi nilai hilang dengan rata-rata tanpa mencatatnya. Pengisian mengubah hasil dan pembaca berhak tahu.
- Jangan membuang outlier diam-diam. Tulis berapa baris yang dibuang dan kenapa.
- Jangan menyimpulkan sebab dari korelasi. Korelasi hanya bilang dua hal bergerak bersama, bukan yang satu menyebabkan yang lain.
- Analisis di repo ini dites lolos di VM ini, lihat `TESTED.md`. Polars sebagai alternatif pandas masih untested karena tidak sempat dipasang saat tes awal, lihat `TESTED.md`.
