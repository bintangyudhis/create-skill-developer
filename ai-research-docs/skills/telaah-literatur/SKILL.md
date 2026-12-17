---
name: telaah-literatur
description: "Membandingkan beberapa sumber pada aspek yang sama, menemukan kesenjangan antar sumber, dan menyusun argumen dari perbandingan itu. Pakai saat pengguna minta literature review, membandingkan paper, mencari research gap, atau menyusun argumen untuk makalah."
---

# Telaah Literatur

Sumber: `assafelovic/gpt-researcher` (Apache-2.0, commit `38bfe6814ef4`), `anthropics/skills` (Apache-2.0, commit `c82f95bc9d46`), `openai/skills` (Apache-2.0 per skill, commit `49f948faa925`), `vercel-labs/agent-skills` (MIT, commit `18e8440f8e9e`). Detail skor ada di `CURATION.md`.

## 1. Tentukan aspek perbandingan sebelum membaca

Telaah yang baik tidak membaca sumber satu per satu lalu menulis kesan
umum. Tentukan dulu aspek yang dibandingkan, misalnya masalah yang
dijawab, metode, data yang dipakai, metrik evaluasi, dan keterbatasan
yang diakui. Aspek yang sama dipakai untuk semua sumber supaya
perbandingan itu setara. Aspek yang muncul belakangan hanya untuk satu
sumber tidak boleh dipakai untuk menilai sumber lain.

Contoh tabel perbandingan di `examples/telaah-literatur/tabel-perbandingan.md`:

| Aspek | Vaswani dkk. (2017) | Lewis dkk. (2020) | OpenAI (2023) |
|---|---|---|---|
| Masalah yang dijawab | Arsitektur sequence to sequence tanpa rekursi | Pra latih denoising untuk generasi teks | Laporan kemampuan model GPT-4 |
| Metode | Transformer, attention saja | BART, encoder decoder denoising | Model bahasa besar, evaluasi luas |
| Data yang dipakai | WMT 2014 Inggris Jerman | Korpora buku dan berita | ? |

Tanda tanya di sel terakhir adalah kesenjangan, bukan hiasan. Sel itu
menandai data yang belum ditemukan dan harus dicari sebelum argumen
ditulis.

## 2. Isi tabel dengan bukti, bukan kesan

Tiap sel diisi dengan bukti yang bisa dilacak ke halaman atau bagian
sumbernya. "Metode yang bagus" bukan bukti. "Transformer dengan
attention saja, tanpa rekursi dan tanpa konvolusi" adalah bukti. Bila
satu sel tidak bisa diisi, tulis tanda tanya dan catat sebagai
kesenjangan. Sel kosong yang dibiarkan begitu saja akan terbaca sebagai
sumber yang tidak punya data itu, padahal mungkin hanya belum dicari.

Periksa kesenjangan tabel dengan
`examples/telaah-literatur/periksa-kesenjangan.py`:

```bash
python3 examples/telaah-literatur/periksa-kesenjangan.py examples/telaah-literatur/tabel-perbandingan.md
```

Hasil yang benar: 3 sumber dibandingkan pada 5 aspek, dan 1
kesenjangan ditemukan, yaitu data yang dipakai OpenAI (2023) belum
diisi. Angka lengkap ada di `TESTED.md`.

## 3. Cari pola dan kesenjangan antar sumber

Setelah tabel terisi, baca tabel per baris, bukan per kolom. Baris yang
menunjukkan semua sumber memakai metrik berbeda adalah kesenjangan
metode. Baris yang menunjukkan satu sumber menutup datanya adalah
kesenjangan keterbukaan. Baris yang menunjukkan klaim yang sama dengan
bukti yang berbeda adalah kesenjangan bukti. Tiga jenis kesenjangan
inilah yang menjadi bahan argumen dan bahan penelitian lanjutan.

Kesenjangan yang ditemukan di tabel contoh:

1. Data yang dipakai OpenAI (2023) tidak tercantum, sehingga klaim
   kemampuan GPT-4 tidak bisa dibandingkan dengan dua sumber lain pada
   aspek yang sama.
2. Tidak ada satu pun sumber yang memakai metrik evaluasi yang sama
   untuk ketiganya, sehingga perbandingan angka lintas sumber tidak sah.
3. Tidak ada sumber yang membahas biaya komputasi dalam satuan yang
   sama.

## 4. Susun argumen dari perbandingan, bukan dari satu sumber

Argumen telaah literatur selalu berbentuk perbandingan. Pola yang
aman: sumber A membuktikan X dengan metode P, sumber B membuktikan Y
dengan metode Q, dan karena P dan Q berbeda, klaim X dan Y tidak bisa
dibaca sebagai perbandingan langsung. Pola ini jujur karena tidak
memaksa sumber yang berbeda untuk saling mengalahkan.

Contoh argumen dari tabel contoh: "Arsitektur Transformer dari Vaswani
menjadi dasar bagi BART dari Lewis, tetapi keduanya diuji pada tolok
ukur yang berbeda, sehingga klaim perbaikan tidak bisa dibaca sebagai
perbandingan langsung. Laporan OpenAI menambah bukti kemampuan model
besar, tetapi menutup detail pelatihan dan datanya, sehingga tidak bisa
dipakai sebagai pembanding yang setara."

## 5. Pakai skill dokumen untuk sumber yang panjang

Untuk sumber yang panjang, pakai skill dokumen yang sudah ada sebelum
membaca manual. Repo `anthropics/skills` berisi skill pembuatan dan
penyuntingan dokumen PDF, DOCX, XLSX, dan PPTX yang dipakai oleh
kemampuan dokumen Claude. Repo `openai/skills` berisi skill `pdf` dan
`notion-research-documentation` yang relevan untuk telaah literatur.
Repo `vercel-labs/agent-skills` berisi kumpulan skill agen yang bisa
dicontoh polanya. Ketiga repo ini dipakai sebagai referensi pola skill,
bukan disalin isinya ke repo ini.

## 6. Batas alat

GPT Researcher butuh kunci API dan masih untested di VM ini. Skill
dokumen dari `anthropics/skills` dan `openai/skills` belum diuji
menjalankan perintahnya di VM ini karena butuh agen Claude Code atau
Codex. Yang teruji jalan adalah pemeriksa kesenjangan
`periksa-kesenjangan.py` pada tabel contoh.
