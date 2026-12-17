---
name: penulisan-teknis
description: "Menulis dokumen teknis yang strukturnya konsisten: bab dan subbab bernomor, tabel dan gambar dengan caption dan rujukan, dan referensi yang bisa dilacak. Pakai saat pengguna minta menulis atau memperbaiki laporan, manual, spesifikasi, atau makalah teknis."
---

# Penulisan Teknis

Sumber: `typst/typst` (Apache-2.0, commit `1af45c6794f4`), `mermaid-js/mermaid` (MIT, commit `37aed1afb1cb`), `terrastruct/d2` (MPL-2.0, commit `bd6dd02fa15b`), `quarto-dev/quarto-cli` (MIT, commit `3884a5a2af5e`), `sphinx-doc/sphinx` (BSD-2-Clause, commit `456bf308c6fd`), `jgm/pandoc` (GPL-2.0, commit `a446671e98e7`), `google-research/arxiv-latex-cleaner` (Apache-2.0, commit `82d0a00a6e38`). Detail skor ada di `CURATION.md`.

## 1. Susun kerangka sebelum menulis isi

Dokumen teknis yang baik ditulis dari kerangka, bukan dari kalimat
pertama. Kerangka minimal berisi pendahuluan, cara kerja, batasan, dan
pengujian. Tiap bab punya satu gagasan. Bila satu bab membahas dua
gagasan yang tidak berhubungan, pecah menjadi dua bab.

Contoh kerangka yang dipakai di repo ini,
`examples/penulisan-teknis/dokumen-contoh.md`:

```text
1. Pendahuluan
   1.1 Latar Belakang
   1.2 Tujuan
2. Cara Kerja
   2.1 Pecah Kalimat
   2.2 Beri Skor
   2.3 Pilih Kalimat
3. Batasan
4. Pengujian
```

## 2. Nomor bab, tabel, dan gambar secara berurutan

Penomoran adalah janji kepada pembaca. Bab bernomor 1, 2, 3 tanpa
lompat. Subbab mengikuti babnya, jadi subbab 2.1 dan 2.2 ada di dalam
bab 2. Tabel dan gambar bernomor berurutan dan tiap nomor punya satu
caption. Rujukan di teks selalu memakai nomor yang sama dengan
captionnya, misalnya "lihat Tabel 1" merujuk pada caption "Tabel 1".

Periksa konsistensi ini dengan `examples/penulisan-teknis/periksa-struktur.py`:

```bash
python3 examples/penulisan-teknis/periksa-struktur.py examples/penulisan-teknis/dokumen-contoh.md
```

Hasil yang benar: 4 bab dengan penomoran berurutan, 5 subbab diperiksa,
dan pesan "Lolos: struktur dokumen konsisten." Angka lengkap ada di
`TESTED.md`. Skrip ini memeriksa bab, subbab, caption gambar dan tabel,
serta rujukan "Bab 1" terhadap bab yang ada.

## 3. Tulis gambar dan tabel sebagai teks, bukan sebagai gambar tempel

Diagram yang ditulis sebagai teks bisa diubah, dicari, dan dilacak
perubahannya di Git. Mermaid cocok untuk flowchart dan diagram urutan
di dokumen Markdown. D2 cocok untuk diagram arsitektur dengan tata
letak otomatis. Keduanya menyimpan diagram sebagai kode, bukan sebagai
berkas gambar.

Contoh Mermaid untuk alur perangkum di dokumen contoh:

```mermaid
flowchart LR
    A[Teks masuk] --> B[Pecah kalimat]
    B --> C[Beri skor]
    C --> D[Pilih kalimat]
    D --> E[Ringkasan keluar]
```

Tabel ditulis dalam Markdown dengan satu baris header, satu baris
pemisah, dan isi yang sejajar. Tiap tabel punya caption di atasnya dan
dirujuk dari teks. Tabel tanpa rujukan di teks adalah tabel yang tidak
dibutuhkan pembaca.

## 4. Pilih alat terbit sesuai tujuan

Alat terbit dipilih dari tujuan akhirnya, bukan dari kebiasaan:

- Typst untuk makalah dan laporan PDF yang rapi tanpa LaTeX yang
  berat. Sintaksnya sederhana dan kompilasinya cepat.
- Quarto untuk dokumen ilmiah yang sama sumbernya bisa menjadi HTML,
  PDF, dan presentasi. Quarto dibangun di atas Pandoc.
- Sphinx untuk dokumentasi proyek perangkat lunak yang besar dengan
  banyak rujukan silang antar halaman.
- Pandoc untuk mengubah satu format dokumen ke format lain, misalnya
  Markdown menjadi DOCX atau LaTeX. Pandoc berlisensi GPL-2.0, jadi
  repo ini hanya menautkannya tanpa menyalin kodenya.
- arxiv-latex-cleaner untuk membersihkan kode LaTeX sebelum dikirim
  ke arXiv, misalnya menghapus komentar dan berkas yang tidak dipakai.

## 5. Tulis kalimat pendek dengan satu gagasan

Kalimat teknis yang baik memuat satu gagasan dan memakai kata kerja
yang jelas. Hindari kalimat yang memuat tiga gagasan sekaligus, dan
hindari kata yang maknanya kabur seperti "bagus" atau "cepat" tanpa
angka. "Perangkum memproses 33 kalimat dalam 0,02 detik" lebih berguna
daripada "Perangkum bekerja dengan cepat". Angka yang dikutip harus
angka yang benar-benar diukur, lihat `TESTED.md`.

## 6. Batas alat

Typst, Mermaid, D2, Quarto, Sphinx, dan Pandoc masih untested di VM
ini karena tidak ada yang terpasang di VM ini. Yang teruji jalan adalah
pemeriksa struktur `periksa-struktur.py` dan konversi Markdown lokal
dengan MarkItDown. Bila kamu memakai salah satu alat di atas, catat
versi dan hasil rendernya di `TESTED.md` milikmu sendiri sebelum
mengklaim dokumenmu sudah benar.
