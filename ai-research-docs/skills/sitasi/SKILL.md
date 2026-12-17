---
name: sitasi
description: "Menulis sitasi dan daftar pustaka dengan format yang benar, membedakan kutipan dan parafrasa, dan menghindari plagiarisme. Pakai saat pengguna minta memformat daftar pustaka, memeriksa sitasi di makalah, atau bertanya cara mengutip sumber dengan benar."
---

# Sitasi

Sumber: `zotero/zotero` (AGPL-3.0, commit `8404ffd67e66`), `retorquere/zotero-better-bibtex` (MIT, commit `0c578ffca7f4`), `citation-style-language/styles` (CC BY-SA 3.0, commit `3e7cf0b65baf`), `jgm/pandoc` (GPL-2.0, commit `a446671e98e7`). Detail skor ada di `CURATION.md`.

## 1. Kumpulkan sumber di satu tempat

Daftar pustaka yang dikelola di banyak berkas akan berantakan. Pakai
satu pustaka untuk satu proyek. Zotero adalah pengelola referensi open
source yang menyimpan metadata, PDF, dan catatan dalam satu pustaka,
dan bisa menyisipkan sitasi ke pengolah kata. Better BibTeX adalah
plugin Zotero yang menjaga kunci sitasi BibTeX tetap stabil dan
mengekspor pustaka ke berkas `.bib` yang rapi untuk LaTeX dan Pandoc.

Zotero berlisensi AGPL-3.0 dan Pandoc berlisensi GPL-2.0, jadi repo ini
hanya menautkan keduanya tanpa menyalin kodenya. Bila kamu memodifikasi
salah satunya dan menjalankannya sebagai layanan jaringan, baca
kewajiban lisensinya dulu.

## 2. Kenali tiga bentuk pemakaian sumber

Tiap kali memakai sumber, pilih satu dari tiga bentuk ini dan tulis
dengan benar:

- Kutipan langsung: salin kata kata sumber persis, beri tanda kutip,
  dan sebut halaman sumbernya. Dipakai hanya untuk definisi atau
  kalimat yang susunan katanya penting.
- Parafrasa: tulis ulang gagasan sumber dengan kalimatmu sendiri, lalu
  beri sitasi. Parafrasa yang hanya mengganti dua atau tiga kata dari
  kalimat asli tetap dihitung sebagai plagiarisme.
- Ringkasan: padatkan beberapa gagasan sumber menjadi satu kalimat
  dengan sitasi. Cara meringkas yang benar ada di skill ringkasan.

## 3. Format sitasi dengan gaya yang diminta

Gaya sitasi ditentukan oleh tempat tulisanmu dikirim, bukan oleh
selera. APA 7 memakai pola penulis dan tahun di dalam teks, IEEE
memakai nomor dalam kurung siku. Jangan mencampur dua gaya dalam satu
dokumen. Repo gaya CSL di `citation-style-language/styles` berisi lebih
dari 12000 gaya sitasi siap pakai dengan lisensi CC BY-SA 3.0,
dihitung lewat code search GitHub pada 13 Des 2026. Zotero
dan Pandoc memakai gaya CSL ini untuk memformat sitasi secara otomatis.

Contoh nyata dari repo ini, `examples/sitasi/sitasi.py`, memformat
tiga entri BibTeX ke gaya APA 7:

```bash
python3 examples/sitasi/sitasi.py examples/sitasi/referensi.bib
```

Hasil yang benar: 3 entri terformat, antara lain "Vaswani, A.,
Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N.,
Kaiser, L., dan Polosukhin, I. (2017). Attention Is All You Need.
Advances in Neural Information Processing Systems, 30." Angka lengkap
ada di `TESTED.md`. Parser di skrip ini sederhana dan hanya menangani
entri article, inproceedings, dan misc. Untuk BibTeX yang rumit, pakai
Zotero atau Pandoc.

## 4. Periksa daftar pustaka sebelum dikirim

Daftar pustaka diperiksa dengan empat pertanyaan sebelum dokumen
dikirim:

1. Apakah tiap sitasi di dalam teks ada di daftar pustaka.
2. Apakah tiap entri di daftar pustaka dikutip di dalam teks.
3. Apakah tiap entri punya penulis, tahun, judul, dan sumber terbit.
4. Apakah tahun dan ejaan nama penulis sama di teks dan di daftar.

Ketidakcocokan antara sitasi di teks dan daftar pustaka adalah
kesalahan paling umum di makalah mahasiswa, dan paling mudah dicek.

## 5. Bedakan sumber primer dan sekunder

Sumber primer adalah sumber asli yang pertama kali melaporkan temuan.
Sumber sekunder adalah sumber yang membahas sumber primer. Kutip sumber
primer bila bisa diakses. Bila hanya bisa mengakses sumber sekunder,
tulis "dikutip dalam" dan sebut keduanya. Mengutip sumber primer yang
tidak pernah dibaca adalah klaim yang tidak jujur.

## 6. Batas alat

Zotero, Better BibTeX, dan Pandoc masih untested di VM ini karena
tidak ada yang terpasang di VM ini. Yang teruji jalan adalah skrip
`sitasi.py` yang memformat tiga entri BibTeX contoh. Gaya CSL dari
repo styles hanya dipakai sebagai referensi format, bukan disalin ke
repo ini.
