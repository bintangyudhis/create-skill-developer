---
name: notebook-reproducible
description: "Menulis notebook Jupyter yang bisa diulang: jalankan dari atas ke bawah tanpa error, struktur sel yang jelas, seed tetap, dan dokumentasi yang menjelaskan kenapa, bukan hanya apa. Pakai saat pengguna minta notebook, analisis interaktif, atau contoh yang bisa dijalankan sel per sel."
---

# Notebook Reproducible

Sumber: `jupyter/notebook` (BSD-3-Clause, commit `1992b5c1f41f`). Detail skor ada di `CURATION.md`.

## 1. Satu tugas per sel

Tiap sel mengerjakan satu hal: baca data, periksa kualitas, bersihkan, ringkas, atau gambar grafik. Sel yang mencampur baca data, bersih, dan grafik dalam satu sel sulit di-debug dan sulit dipakai ulang.

Contoh struktur dari repo ini, `examples/notebook/contoh-notebook.ipynb`:

1. Markdown judul dan tujuan notebook
2. Kode baca CSV dan tampilkan bentuk data
3. Markdown kenapa kualitas data diperiksa dulu
4. Kode periksa nilai hilang, duplikat, ejaan kategori, dan jumlah tidak valid
5. Markdown aturan bersih
6. Kode bersihkan data dan hitung pendapatan
7. Markdown rencana ringkasan
8. Kode ringkas per kategori dan per toko, lalu simpan hasil bersih
9. Kode gambar grafik pendapatan per kategori

## 2. Harus jalan dari atas ke bawah

Aturan paling penting: pilih Restart dan Run All, notebook harus selesai tanpa error. Notebook yang hanya jalan bila sel dijalankan loncat-loncat bukan notebook yang bisa diulang.

Cara menjaga aturan ini:

- Jangan pakai variabel yang dibuat di sel yang sudah dihapus.
- Jangan mengandalkan urutan eksekusi manual. Tiap sel hanya memakai hasil sel di atasnya.
- Nomor eksekusi di tiap sel harus berurutan setelah Run All.

## 3. Tulis kenapa, bukan hanya apa

Sel Markdown menjelaskan alasan keputusan, bukan mengulang kode. Contoh yang benar: "Buang baris yang jumlahnya hilang karena pendapatan tidak bisa dihitung tanpa jumlah." Contoh yang salah: "Kode di bawah membuang baris."

Dokumentasi yang wajib ada di notebook:

- Sumber data dan tanggal diambilnya.
- Aturan bersih dan alasan tiap aturan.
- Asumsi yang dipakai, contohnya mata uang Rupiah dan tanggal dalam WIB.
- Batas hasil, contohnya data hanya 30 baris dari dua toko selama 11 hari.

## 4. Kunci seed dan versi pustaka

Bila notebook memakai angka acak, tulis `random_state` atau `np.random.seed` dengan angka tetap. Tanpa seed tetap, tiap jalan memberi hasil beda dan tidak bisa dibandingkan.

Catat versi pustaka di sel pertama atau di akhir notebook:

```python
import pandas, numpy, matplotlib, sklearn
print(pandas.__version__, numpy.__version__, matplotlib.__version__, sklearn.__version__)
```

Di VM ini versi yang teruji: pandas 3.1.2, NumPy 2.5.5, Matplotlib 3.11.2, scikit-learn 1.10.0. Lihat `TESTED.md`.

## 5. Jangan simpan output besar di notebook

Output yang tersimpan di berkas `.ipynb` membuat diff Git tidak terbaca dan berkas membengkak. Aturan di repo ini:

- Grafik disimpan sebagai berkas PNG terpisah, bukan hanya tampil di sel.
- Tabel besar disimpan sebagai CSV, bukan dicetak penuh di sel.
- Sebelum commit, bersihkan output dengan perintah Jupyter atau simpan notebook tanpa output seperti contoh di repo ini. Pemeriksa repo ini memastikan notebook contoh tidak menyimpan output, lihat `examples/scripts/check-data-ml.py`.

## 6. Batas

- Notebook contoh di repo ini strukturnya tervalidasi JSON dan nbformat 4, tapi eksekusi sel per sel di Jupyter belum dites karena Jupyter tidak terpasang di VM ini. Label `untested`, lihat `TESTED.md`.
- Notebook bukan pengganti skrip untuk pipeline yang jalan otomatis. Bila langkah harus jalan tiap hari tanpa manusia, pindah ke skrip Python seperti `examples/analisis/analisis_penjualan.py`.
- Jangan menyimpan secret, token, atau kata sandi di sel notebook. Pakai environment variable.
