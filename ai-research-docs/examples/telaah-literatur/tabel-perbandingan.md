# Tabel Perbandingan: Tiga Pendekatan Ringkasan Otomatis

Tabel ini adalah bahan latihan skill telaah literatur. Tiga sumber
dibandingkan pada lima aspek yang sama supaya kesenjangan terlihat.
Kolom kosong atau berisi tanda tanya adalah kesenjangan yang harus
diisi sebelum argumen ditulis.

| Aspek | Vaswani dkk. (2017) | Lewis dkk. (2020) | OpenAI (2023) |
|---|---|---|---|
| Masalah yang dijawab | Arsitektur sequence to sequence tanpa rekursi | Pra latih denoising untuk generasi teks | Laporan kemampuan model GPT-4 |
| Metode | Transformer, attention saja | BART, encoder decoder denoising | Model bahasa besar, evaluasi luas |
| Data yang dipakai | WMT 2014 Inggris Jerman | Korpora buku dan berita | ? |
| Metrik evaluasi | BLEU | ROUGE, BLEU | Tolok ukur kemampuan umum |
| Keterbatasan yang diakui | Butuh data latih besar | Biaya pra latih tinggi | Detail pelatihan tidak dibuka |

## Kesenjangan yang ditemukan

1. Data yang dipakai OpenAI (2023) tidak tercantum. Tanpa data itu,
   klaim kemampuan GPT-4 tidak bisa dibandingkan dengan dua sumber lain
   pada aspek yang sama.
2. Tidak ada satu pun sumber yang memakai metrik evaluasi yang sama
   untuk ketiganya. Vaswani memakai BLEU, Lewis memakai ROUGE, OpenAI
   memakai tolok ukur umum. Perbandingan angka lintas sumber tidak sah.
3. Tidak ada sumber yang membahas biaya komputasi dalam satuan yang
   sama. Keterbatasan biaya disebut oleh Lewis, tetapi tidak ada angka
   yang bisa dibandingkan.

## Argumen yang bisa disusun

Arsitektur Transformer dari Vaswani menjadi dasar bagi BART dari Lewis,
tetapi keduanya diuji pada tolok ukur yang berbeda, sehingga klaim
perbaikan tidak bisa dibaca sebagai perbandingan langsung. Laporan
OpenAI menambah bukti kemampuan model besar, tetapi menutup detail
pelatihan dan datanya, sehingga tidak bisa dipakai sebagai pembanding
yang setara. Kesenjangan ini menjadi alasan untuk penelitian lanjutan
yang menguji ketiga pendekatan pada data dan metrik yang sama.
