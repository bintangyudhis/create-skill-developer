---
name: report-writing
description: Tulis laporan bug bounty siap kirim dengan langkah reproduksi, dampak, dan rekomendasi perbaikan. Pakai saat temuan sudah terbukti dan perlu dikirim ke HackerOne, Bugcrowd, atau Intigriti, dan saat laporan ditolak karena tidak bisa direproduksi.
---

# Penulisan Laporan Bug Bounty

Laporan yang bagus bisa direproduksi oleh tim triase tanpa bertanya lagi. Isinya: judul yang jelas, langkah reproduksi yang bisa diikuti, bukti, dampak, dan rekomendasi perbaikan. Template siap isi ada di `templates/bug-report.md`.

Batas: laporan hanya berisi bukti secukupnya. Jangan lampirkan data pengguna lain, jangan lampirkan dump besar, jangan umumkan temuan sebelum pemilik memberi izin.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: OWASP WSTG dan OWASP CheatSheetSeries.

## Struktur laporan

1. Judul: jenis celah dan lokasi. Contoh: "Reflected XSS di parameter q pada /search".
2. Severity: ajukan severity dengan alasan, bukan sekadar label. Sebutkan apa yang bisa dilakukan penyerang.
3. Langkah reproduksi: daftar bernomor, dari kondisi awal sampai bukti terlihat. Tulis persis perintah dan URL yang dipakai.
4. Bukti: respons, tangkapan layar, atau log yang dipotong ke bagian relevan.
5. Dampak: apa yang bisa dilakukan penyerang dengan celah ini, dan siapa yang terkena.
6. Rekomendasi perbaikan: satu perbaikan utama yang jelas, bukan daftar panjang.

## Contoh laporan terisi dari lab repo ini

Judul: Reflected XSS di parameter q pada /search.

Langkah reproduksi:

1. Buka lab lokal di `http://127.0.0.1:8766/`.
2. Jalankan perintah berikut:

```bash
curl -s "http://127.0.0.1:8766/search?q=%3Cscript%3Ealert(1)%3C/script%3E"
```

3. Lihat respons.

Bukti, output nyata dari tes di VM ini pada 2026-12-13:

```text
<h1>Hasil cari: <script>alert(1)</script></h1><p><a href='/'>Kembali</a></p>
```

Tag script tampil mentah di respons, tanpa escape.

Dampak: input di kolom cari tampil tanpa escape. Penyerang bisa membuat tautan yang menjalankan skrip di browser korban yang login, lalu melakukan aksi atas nama korban.

Rekomendasi perbaikan: encode output sesuai konteks HTML sebelum menampilkan input, dan tambah Content Security Policy sebagai lapisan tambahan.

## Aturan bukti yang baik

- Satu bukti per klaim. Klaim tanpa bukti ditolak triase.
- Potong tangkapan layar ke bagian relevan. Jangan kirim layar penuh berisi data lain.
- Tulis versi dan waktu pengujian. Contoh: "Diuji 2026-12-13 di lab lokal repo ini".
- Bila temuan butuh dua akun, tulis jelas akun mana yang melakukan apa. Jangan tulis "akun korban" tanpa menjelaskan akun itu milikmu sendiri.
- Bila laporan ditolak sebagai duplikat, baca laporan duplikat yang dirujuk dan bandingkan langkah reproduksinya sebelum membalas.

## Kesalahan yang sering membuat laporan ditolak

- Langkah reproduksi melompat. Tim triase tidak bisa mengikuti karena satu langkah hilang.
- Bukti berupa teori, bukan respons nyata. Tulis "seharusnya bisa" tanpa bukti sama dengan tidak ada temuan.
- Dampak dilebih-lebihkan. Tulis dampak yang benar-benar terbukti, bukan skenario yang belum diuji.
- Laporan berisi banyak celah sekaligus. Satu laporan untuk satu celah, supaya triase bisa memberi severity yang tepat.
- Melampirkan data pengguna lain sebagai bukti. Ini melanggar aturan hampir semua program.

## Sesudah laporan dikirim

- Jawab pertanyaan triase dengan cepat dan dengan bukti tambahan, bukan dengan argumen panjang.
- Jangan menguji ulang target yang sama sesudah laporan dikirim, kecuali triase meminta.
- Jangan umumkan temuan sebelum program memberi izin. Beberapa program memberi izin sesudah perbaikan selesai.
