---
name: web-vuln-xss
description: Uji cross-site scripting di lab sendiri dan buktikan input tampil tanpa escape. Pakai saat perlu memeriksa reflected XSS dan stored XSS, membedakan konteks HTML dan atribut, dan menulis rekomendasi perbaikan berupa output encoding dan Content Security Policy.
---

# Cross-Site Scripting dari Sudut Penyerang

XSS terjadi bila input pengguna ditampilkan kembali di halaman tanpa escape. Browser korban lalu menjalankan input itu sebagai kode.

Batas: hanya uji di lab sendiri. Payload di sini hanya `alert(1)` untuk pembuktian, tidak mencuri cookie dan tidak memanggil server luar.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: OWASP WSTG dan OWASP CheatSheetSeries.

## Jenis XSS

- Reflected: input di URL langsung tampil di respons. Satu request cukup untuk membuktikan.
- Stored: input tersimpan lalu tampil ke pengguna lain. Buktikan dengan akun demomu sendiri, jangan kirim payload ke pengguna lain.
- DOM: input diproses JavaScript di browser. Buktikan dengan melihat sumber halaman dan perilaku browser, bukan tebakan.

## Cara menguji

1. Cari tempat input tampil kembali: kolom cari, pesan error, nama profil.
2. Kirim string penanda polos dulu, misalnya `XSSMARKER123`, dan cari string itu di respons.
3. Bila penanda muncul tanpa escape, kirim `<script>alert(1)</script>` dan lihat responsnya.
4. Catat konteksnya: di dalam tag HTML, di dalam atribut, atau di dalam JavaScript. Perbaikan berbeda per konteks.

## Contoh input ke output nyata di lab repo ini

Jalankan lab dulu:

```bash
python3 examples/lab/lab.py
```

Input:

```bash
curl -s "http://127.0.0.1:8765/search?q=%3Cscript%3Ealert(1)%3C/script%3E"
```

Output nyata dari tes di VM ini pada 2026-12-13:

```text
<h1>Hasil cari: <script>alert(1)</script></h1><p><a href='/'>Kembali</a></p>
```

Tag script tampil mentah di respons, tanpa escape. Itu bukti reflected XSS di lab ini. Di browser, halaman yang sama akan menjalankan `alert(1)`.

Perintah penanda untuk membedakan:

```bash
curl -s "http://127.0.0.1:8765/search?q=test" 
```

Output:

```text
<h1>Hasil cari: test</h1><p><a href='/'>Kembali</a></p>
```

Input normal tampil apa adanya, input script juga tampil apa adanya. Tidak ada escape di keduanya.

## Rekomendasi perbaikan

- Escape output sesuai konteks: HTML escape untuk isi tag, attribute escape untuk atribut, JavaScript escape untuk kode.
- Pasang Content Security Policy yang ketat, misalnya larang inline script.
- Pakai framework yang otomatis escape output, dan jangan matikan fitur itu.
- Uji ulang dengan payload yang sama setelah perbaikan, dan pastikan tag script tampil sebagai teks, bukan sebagai tag.

## Batas

- Jangan pakai payload pencuri cookie, keylogger, atau pemanggil server luar. Pembuktian `alert(1)` sudah cukup.
- Stored XSS hanya diuji dengan akun demomu sendiri di lab sendiri.
- Satu payload yang gagal bukan bukti aman. Coba konteks lain, tapi tetap di lab sendiri.
