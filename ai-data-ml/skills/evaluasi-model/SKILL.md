---
name: evaluasi-model
description: "Menilai model machine learning dengan metrik yang benar: train dan test split, precision, recall, F1, confusion matrix, dan cara membaca hasil tanpa klaim berlebihan. Pakai saat pengguna minta penilaian model, perbandingan model, atau penjelasan arti skor evaluasi."
---

# Evaluasi Model

Sumber: `scikit-learn/scikit-learn` (BSD-3-Clause, commit `d42ef1273969`), `evidentlyai/evidently` (Apache-2.0, commit `34771fe41c08`), `statsmodels/statsmodels` (BSD-3-Clause, commit `f9cf757df23b`). Detail skor ada di `CURATION.md`.

## 1. Jangan menilai model pada data train

Skor pada data train hampir selalu bagus karena model sudah melihat data itu. Nilai yang jujur hanya datang dari data yang tidak dipakai saat training. Itu alasan train dan test split wajib ada sebelum model dilatih, dan test hanya dipakai sekali di akhir.

Bila data kecil, pakai cross validation sebagai tambahan: bagi data jadi beberapa lipatan, latih dan nilai bergiliran, lalu laporkan rata-rata dan simpangan. Cross validation bukan pengganti test set, tapi memberi gambaran stabilitas yang lebih baik daripada satu split.

## 2. Pilih metrik sesuai masalah

- Klasifikasi seimbang: akurasi boleh dipakai, tapi tetap tampilkan precision, recall, dan F1 per kelas.
- Klasifikasi tidak seimbang: akurasi menipu. Model yang selalu memprediksi kelas mayoritas bisa berakurasi tinggi sambil tidak pernah menemukan kelas langka. Pakai precision, recall, dan F1 per kelas, dan baca confusion matrix.
- Regresi: pakai MAE atau RMSE, dan sebutkan satuannya. RMSE dalam Rupiah berarti rata-rata kesalahan prediksi dalam Rupiah. Jangan melaporkan R2 saja tanpa menyebut error dalam satuan asli.

## 3. Baca confusion matrix baris per baris

Confusion matrix menjawab pertanyaan: kelas apa yang tertukar dengan kelas apa. Contoh nyata dari repo ini, hasil `examples/pipeline/train_model.py` pada dataset Iris:

```text
[[10  0  0]
 [ 0  9  1]
 [ 0  1  9]]
```

Baris adalah label asli, kolom adalah prediksi. Bacanya: setosa benar 10 dari 10, versicolor benar 9 dari 10 dengan 1 tertukar jadi virginica, virginica benar 9 dari 10 dengan 1 tertukar jadi versicolor. Kesimpulan yang benar: model membedakan setosa dengan sempurna, tapi versicolor dan virginica kadang tertukar. Kesimpulan yang salah: model sudah 93 persen benar sehingga siap dipakai untuk semua bunga.

## 4. Laporkan angka beserta ukurannya

Tiap skor evaluasi harus disertai jumlah data test dan cara splitnya. Contoh laporan yang benar dari repo ini: akurasi test 0.9333 pada 30 baris test, split 80 persen train dan 20 persen test, stratify, random_state 42. Tanpa info itu, angka 0.9333 tidak bisa dibandingkan dengan apa pun.

Aturan pelaporan:

- Sebutkan ukuran test set dan apakah split di-stratify.
- Sebutkan metrik per kelas, bukan hanya rata-rata.
- Sebutkan berapa baris yang salah dan di kelas mana, bukan hanya skor akhirnya.
- Jangan membulatkan 0.9333 menjadi 93 persen lalu menulis model 93 persen akurat tanpa konteks.

## 5. Pantau model setelah deploy

Model yang bagus hari ini bisa memburuk saat data berubah. Evidently dibuat untuk memantau data drift dan penurunan performa model di produksi. Untuk latihan, cukup bandingkan distribusi fitur data baru dengan data train secara berkala dan catat bila perbedaannya besar. Bila performa turun, jangan menaikkan klaim, turunkan dan selidiki.

## 6. Batas

- Contoh evaluasi di repo ini dites lolos, lihat `TESTED.md`. Evidently dan cross validation masih untested di VM ini, lihat `TESTED.md`.
- Jangan mengklaim model siap produksi dari satu kali evaluasi pada dataset kecil. Dataset Iris punya 150 baris dan tiga kelas yang mudah dipisah.
- Jangan memilih model berdasarkan skor test lalu melaporkan skor test yang sama sebagai bukti. Bila model dipilih dari beberapa kandidat memakai test set, skor itu sudah tidak murni lagi. Pakai validation set terpisah untuk memilih, dan test set hanya untuk laporan akhir.
