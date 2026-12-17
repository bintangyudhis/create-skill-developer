# Hasil Tes

Semua tes di bawah ini benar-benar dijalankan di VM ini pada 13 Des 2026. Yang belum diuji diberi label `untested` beserta alasannya.

Lingkungan tes: Python 3.12.3, virtualenv `~/.venvs/ml-test` dengan pandas 3.1.2, NumPy 2.5.5, Matplotlib 3.11.2, Seaborn 0.13.2, scikit-learn 1.10.0, Pydantic 2.14.4, Polars 2.2.0, dan nbformat terpasang. Sistem Python VM juga sudah punya pandas, NumPy, Matplotlib, dan Seaborn, tapi tidak punya scikit-learn, Pydantic, dan Polars.

Catatan lingkungan: pemasangan awal gagal dua kali sebelum berhasil. Pertama, `pip install --user` ditolak PEP 668 karena Python sistem berstatus externally managed. Kedua, virtualenv di `/tmp` gagal karena `/tmp` hanya tmpfs 512 MB dan kehabisan ruang saat memasang scikit-learn. Yang berhasil adalah virtualenv di home (`~/.venvs/ml-test`) dengan `TMPDIR` diarahkan ke home.

## 1. Skrip pemeriksa contoh

Perintah yang dijalankan:

```bash
python3 examples/scripts/check-data-ml.py
```

Hasil: semua pemeriksaan lolos, kode keluar 0. Yang diperiksa: tanpa em dash, en dash, dan emoji di 12 berkas Markdown, LICENSE ada, README memuat panduan 5 menit, dataset contoh 30 baris dengan 6 kolom, notebook format nbformat 4 dengan 9 sel tanpa output tersimpan, ketiga contoh jalan dan memberi angka kunci yang benar, berkas bersih 26 baris, grafik pendapatan ada, dan hasil evaluasi ada.

Satu kegagalan sempat terjadi saat pengembangan: pemeriksa mengharapkan 8 sel notebook padahal notebook berisi 9 sel. Pemeriksa dan daftar struktur di skill notebook diperbaiki, lalu pemeriksaan lolos.

## 2. Contoh analisis penjualan

Perintah yang dijalankan:

```bash
python3 examples/analisis/analisis_penjualan.py
```

Hasil:

| Ukuran | Nilai |
|---|---|
| Baris masuk | 30 |
| Nilai hilang di jumlah | 1 |
| Nilai hilang di harga_satuan | 1 |
| Baris duplikat | 1 |
| Nilai kategori mentah | Elektronik, Minuman, elektronik, minuman |
| Baris jumlah nol atau negatif | 1 |
| Baris bersih | 26 |
| Total pendapatan | Rp12,581,000 |
| Pendapatan Elektronik | Rp6,457,000 |
| Pendapatan Minuman | Rp6,124,000 |
| Pendapatan Gaiden Pusat | Rp6,926,000 |
| Pendapatan Gaiden Cabang | Rp5,655,000 |

Berkas yang dihasilkan: `examples/data/penjualan-bersih.csv` (26 baris) dan `examples/analisis/pendapatan-per-kategori.png` (14 KB).

## 3. Contoh pipeline ML

Perintah yang dijalankan:

```bash
python3 examples/pipeline/train_model.py
```

Hasil: Train 120 baris, Test 30 baris, akurasi test 0.9333. Laporan klasifikasi: setosa precision, recall, dan F1 1.00, versicolor dan virginica masing-masing 0.90. Confusion matrix `[[10, 0, 0], [0, 9, 1], [0, 1, 9]]`, dua baris salah klasifikasi antara versicolor dan virginica. Hasil lengkap tersimpan di `examples/pipeline/hasil-evaluasi.txt`.

## 4. Contoh validasi skema

Perintah yang dijalankan:

```bash
python3 examples/validasi/validasi_skema.py
```

Hasil: 27 baris valid, 3 baris tidak valid. Baris 10 jumlah kosong, baris 14 jumlah negatif, baris 23 harga kosong. Catatan: baris duplikat lolos validasi skema karena validasi tidak memeriksa duplikat, jadi baris bersih akhir adalah 26, bukan 27.

## 5. Notebook contoh

Perintah yang dijalankan:

```bash
python3 -c "import json
nb = json.load(open('examples/notebook/contoh-notebook.ipynb'))
print(len(nb['cells']))"
```

Hasil: 9 sel, format nbformat 4. Validasi dengan pustaka nbformat lolos tanpa warning setelah tiap sel diberi id. Isi sel memakai kode yang sama dengan skrip analisis, jadi angka yang keluar harus sama bila dijalankan.

## Untested

- Eksekusi sel notebook di Jupyter: Jupyter tidak terpasang di VM ini, jadi notebook hanya tervalidasi strukturnya, bukan dijalankan sel per sel.
- Polars: terpasang versi 2.2.0 tapi tidak dipakai di contoh mana pun, hanya disebut sebagai alternatif di skill.
- DuckDB, Great Expectations, DVC, MLflow, XGBoost, LightGBM, Evidently, dan statsmodels: tidak dipasang di VM ini, hanya dikurasi lewat API GitHub dan disebut di skill sebagai referensi.
- Seaborn: terpasang versi 0.13.2 dan impornya jalan, tapi tidak ada contoh grafik Seaborn yang dijalankan. Contoh grafik di repo ini memakai Matplotlib.
- Ketiga perintah `claude mcp add` (MCP Jupyter, MCP Postgres, dan server dari Python SDK): belum dijalankan, tidak ada Claude Code dan kunci MCP di VM ini.
- Cross validation dan Evidently di skill evaluasi model: disebut sebagai cara menilai, tapi tidak dijalankan pada contoh.
