---
name: data-engineering
description: "Data engineering dasar untuk agen coding: ingest data dari berkas dan database, transformasi yang bisa diulang, validasi skema data, dan versioning dataset. Pakai saat pengguna minta pipeline data, pembersihan otomatis, validasi CSV, atau penyiapan data untuk model."
---

# Data Engineering Dasar

Sumber: `duckdb/duckdb` (MIT, commit `bdceff3c1f15`), `pola-rs/polars` (MIT, commit `7622d31a7832`), `pydantic/pydantic` (MIT, commit `fbe42e128643`), `fivetran/great_expectations` (Apache-2.0, commit `a59334170ab6`), `treeverse/dvc` (Apache-2.0, commit `b59add99ee66`). Detail skor ada di `CURATION.md`.

## 1. Ingest: baca data tanpa mengubah aslinya

Berkas sumber tidak pernah diubah oleh pipeline. Pipeline membaca berkas sumber, menulis hasil ke berkas baru, dan mencatat sumber plus tanggal baca. Bila berkas sumber berubah, hasil lama masih bisa ditelusuri ke sumber yang lama.

Untuk data tabular kecil sampai menengah, DuckDB bisa membaca CSV dan Parquet langsung dengan SQL tanpa server database. Untuk data yang muat di memori dan butuh transformasi cepat, Polars adalah alternatif pandas yang lebih cepat pada operasi kolom.

## 2. Transformasi: satu fungsi satu langkah

Tiap langkah transformasi ditulis sebagai fungsi yang jelas masukan dan keluarannya: baca mentah, bersihkan, gabung, agregasi. Fungsi yang mencampur baca, bersih, dan agregasi sulit dites satu per satu.

Contoh langkah dari repo ini, `examples/analisis/analisis_penjualan.py`: baca CSV mentah, buang baris tidak valid, samakan ejaan kategori, hitung pendapatan, lalu tulis CSV bersih. Tiap langkah bisa diperiksa hasilnya sebelum lanjut ke langkah berikut.

## 3. Validasi skema sebelum data dipakai

Validasi skema memastikan data yang masuk punya tipe dan aturan yang benar sebelum dihitung atau dilatih. Contoh dari repo ini, `examples/validasi/validasi_skema.py`, memakai Pydantic:

```python
from pydantic import BaseModel, field_validator
from datetime import date

class BarisPenjualan(BaseModel):
    tanggal: date
    produk: str
    kategori: str
    jumlah: int
    harga_satuan: float
    toko: str

    @field_validator("jumlah")
    @classmethod
    def jumlah_positif(cls, nilai):
        if nilai <= 0:
            raise ValueError("jumlah harus di atas nol")
        return nilai
```

Hasil nyata dari menjalankan skrip itu pada dataset repo ini: 27 baris valid dan 3 baris tidak valid. Baris 10 jumlah kosong, baris 14 jumlah negatif, baris 23 harga kosong. Catatan jujur: validasi skema tidak menangkap duplikat, jadi baris duplikat lolos validasi dan baru tertangkap di langkah bersih. Jumlah baris bersih akhir adalah 26, bukan 27.

Untuk validasi yang lebih besar dan berbasis ekspektasi, seperti memeriksa rentang nilai dan kelengkapan kolom di banyak berkas, pakai Great Expectations. Untuk versioning dataset dan model, pakai DVC supaya dataset besar tidak masuk Git tapi tetap terlacak versinya.

## 4. Simpan hasil dalam format yang tepat

- CSV untuk data kecil dan pertukaran dengan manusia.
- Parquet untuk data besar dan pipeline, karena tipenya terjaga dan ukurannya lebih kecil.
- Jangan menyimpan dataset besar di Git. Pakai DVC atau penyimpanan objek, dan simpan hanya metadata dan skrip di Git.

## 5. Uji pipeline dengan data kecil yang diketahui jawabannya

Sebelum menjalankan pipeline pada data asli, buat dataset kecil seperti `examples/data/contoh-penjualan.csv` di repo ini dan hitung jawaban yang benar dengan tangan. Bila pipeline memberi jawaban yang sama, pipeline bisa dipercaya. Bila beda, selidiki sebelum menyalahkan data.

Pemeriksa repo ini, `examples/scripts/check-data-ml.py`, menjalankan ketiga contoh dan memeriksa angka kuncinya: 26 baris bersih, total Rp12,581,000, akurasi 0.9333, dan 27 baris valid. Bila satu angka berubah tanpa alasan, pemeriksaan gagal dan harus diselidiki.

## 6. Batas

- Contoh validasi Pydantic di repo ini dites lolos, lihat `TESTED.md`. DuckDB, Polars, Great Expectations, dan DVC masih untested karena tidak dipasang di VM ini, lihat `TESTED.md`.
- Skill ini membahas data engineering dasar untuk latihan dan proyek kecil. Pipeline produksi butuh orkestrasi, monitoring, dan penanganan gagal yang tidak dibahas di sini.
- Jangan mengakses database orang lain tanpa izin. Contoh di repo ini hanya memakai berkas lokal dan dataset bawaan pustaka.
