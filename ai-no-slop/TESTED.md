# Hasil Tes

Semua tes di bawah ini benar-benar dijalankan di VM ini pada 13 Des 2026. Yang belum diuji diberi label `untested` beserta alasannya.

## 1. Skrip pemeriksa tulisan

Perintah yang dijalankan:

```bash
python3 examples/scripts/check-tulisan.py examples/contoh-buruk.txt
python3 examples/scripts/check-tulisan.py examples/contoh-baik.txt
```

Hasil:

| Berkas | Temuan | Kode keluar |
|---|---|---|
| `examples/contoh-buruk.txt` | 10 | 1 |
| `examples/contoh-baik.txt` | 0 | 0 |

Rincian 10 temuan di contoh buruk: baris 3 menangkap kata hiasan `seamless` dan `luar biasa`, pembuka klise `mari kita bahas` dan `pada artikel ini`, dan klaim besar `revolusioner`. Baris 5 menangkap klaim besar `dipercaya ribuan` dan `momen penting`. Baris 14 menangkap kata hiasan `era baru` dan penutup klise `semoga membantu` dan `beri tahu saya`.

## 2. Dogfood: skrip dijalankan pada repo ini sendiri

Perintah yang dijalankan:

```bash
python3 examples/scripts/check-tulisan.py README.md setup.md CURATION.md \
  templates/review-checklist.md skills/*/SKILL.md examples/*.md examples/*.txt
```

Hasil per berkas:

| Berkas | Temuan | Keterangan |
|---|---|---|
| `README.md` | 0 | Sempat 1 temuan sebelum perbaikan, frasa `tanpa basa-basi` di daftar aturan. Sudah diperbaiki jadi `tanpa kata marketing hasil generate`, lalu dites ulang 0 temuan. |
| `setup.md` | 0 | |
| `CURATION.md` | 0 | |
| `skills/desain-anti-slop/SKILL.md` | 0 | |
| `skills/kode-anti-slop/SKILL.md` | 0 | |
| `skills/riset-anti-slop/SKILL.md` | 0 | |
| `skills/prompt-gambar-anti-slop/SKILL.md` | 0 | |
| `skills/tulis-anti-slop/SKILL.md` | 42 | Semua temuan ada di dalam definisi pola atau kutipan contoh buruk yang sengaja dikutip. Bukan pemakaian di prosa repo sendiri. |
| `skills/laporan-anti-slop/SKILL.md` | 10 | Semua temuan ada di dalam daftar kata yang dilarang atau kutipan contoh buruk yang sengaja dikutip. |
| `templates/review-checklist.md` | 26 | Semua temuan ada di dalam daftar kata yang dilarang yang memang harus disebutkan di checklist. |
| `examples/review-teks.md` | 9 | Kutipan teks buruk yang sedang direview. |
| `examples/review-desain.md` | 2 | Kutipan headline draf yang sedang direview. |
| `examples/review-kode.md` | 0 | |
| `examples/contoh-baik.txt` | 0 | |
| `TESTED.md` | 11 | Semua temuan ada di baris 21 yang merinci temuan contoh buruk dan baris 36 yang mengutip frasa README sebelum perbaikan. Keduanya kutipan yang sedang didokumentasikan. |

Kesimpulan dogfood: skrip memeriksa kata, bukan konteks. Skrip tidak bisa membedakan kutipan contoh buruk dari pemakaian nyata. Karena itu skrip adalah pelengkap, bukan pengganti review manual dengan checklist. Temuan di luar kutipan sudah diperbaiki, dan README yang sempat 1 temuan sudah 0 setelah perbaikan.

## 3. Aturan tulisan repo

Pemeriksaan karakter langsung pada semua berkas Markdown, teks, dan Python di repo ini:

| Pemeriksaan | Hasil |
|---|---|
| Karakter em dash (U+2014) | 0 di semua berkas. Skrip memakai escape `\u2014`, bukan karakter aslinya. |
| Karakter en dash (U+2013) | 0 di semua berkas. Skrip memakai escape `\u2013`, bukan karakter aslinya. |
| Emoji | 0 di semua berkas. |
| Titik koma di prosa | 0 di semua berkas. Titik koma hanya ada di dalam blok kode JavaScript di `skills/kode-anti-slop/SKILL.md` (31) dan `examples/review-kode.md` (15), sebagai terminator statement. |

## 4. Tautan sumber luar

| Tautan | Hasil |
|---|---|
| API GitHub `miqdadbadjuber/anti-slop` | 200, dicek 13 Des 2026 |
| API GitHub `Nutlope/hallmark` | 200, dicek 13 Des 2026 |
| `https://ffmpeg.org/documentation.html` | 200, dicek 13 Des 2026, dipakai sebagai contoh tautan yang sudah dibuka di skill riset |

## 5. Tiga contoh review

| Contoh | Temuan | Status |
|---|---|---|
| `examples/review-teks.md` | 9 kelompok temuan pada `contoh-buruk.txt` | Selesai. Versi yang diperbaiki ada di `contoh-baik.txt`, skrip 0 temuan. |
| `examples/review-desain.md` | 15 temuan pada draf landing page Taskflow | Selesai sebagai review. Draf Taskflow adalah draf yang ditulis khusus sebagai bahan review, bukan halaman nyata. |
| `examples/review-kode.md` | 11 temuan pada potongan JavaScript | Selesai sebagai review. Versi yang diperbaiki ditulis di berkas yang sama. |

## Untested

| Item | Alasan |
|---|---|
| Potongan kode JavaScript yang diperbaiki di `examples/review-kode.md` | Potongan mandiri tanpa proyek dan tanpa runtime Node di alur tes ini. Polanya memakai `fetch` dan `res.ok` dari API web standar yang terdokumentasi, tapi belum dijalankan. |
| Pemasangan skill ke Claude Code dan Cursor | Tidak ada instalasi Claude Code atau Cursor di VM ini. Langkah di `setup.md` mengikuti pola yang sama dengan repo saudara di program ini. |
| Review desain pada halaman web nyata | Tidak ada browser dan tidak ada halaman nyata yang direview di VM ini. Contoh review desain memakai draf yang ditulis khusus sebagai bahan review. |
| Skrip pemeriksa pada teks berbahasa Inggris yang panjang | Hanya diuji pada dua contoh pendek di repo ini. Daftar kata Inggris di skrip diambil dari skill tulis, tapi belum diuji pada dokumen Inggris yang panjang. |
