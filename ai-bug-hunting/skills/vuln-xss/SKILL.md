---
name: vuln-xss
description: Uji cross-site scripting di dalam scope resmi dan buktikan input tampil tanpa escape. Pakai saat menemukan input yang tampil kembali di halaman, dan saat perlu menulis dampak XSS untuk laporan bounty tanpa mencuri data siapa pun.
---

# XSS dari Sudut Pemburu Bug

XSS terjadi bila input pengguna ditampilkan kembali di halaman tanpa escape. Browser korban lalu menjalankan input itu sebagai kode.

Batas: hanya uji di lab sendiri atau di program bounty resmi. Payload di sini hanya `alert(1)` untuk pembuktian. Jangan mencuri cookie, jangan memanggil server luar, jangan mengirim payload ke pengguna lain. Untuk stored XSS, buktikan dengan akun demomu sendiri.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: OWASP WSTG, OWASP CheatSheetSeries, dan dalfox.

## Langkah 1. Cari tempat input tampil kembali

Tempat yang sering rentan: kolom cari, pesan error, nama profil, komentar, parameter redirect. Kirim string penanda polos dulu, misalnya `XSSMARKER123`, lalu cari string itu di respons.

## Langkah 2. Bedakan konteks

Perbaikan berbeda per konteks, jadi catat di mana penanda muncul:

- Di dalam tag HTML, misalnya `<h1>XSSMARKER123</h1>`.
- Di dalam atribut, misalnya `<input value="XSSMARKER123">`.
- Di dalam JavaScript, misalnya `var q = "XSSMARKER123"`.

## Langkah 3. Kirim payload pembuktian

Bila penanda muncul tanpa escape, kirim `<script>alert(1)</script>` dan lihat responsnya. Satu payload cukup. Jangan memakai payload yang mengirim data ke server luar.

## Contoh input ke output nyata di lab repo ini

Jalankan lab dulu:

```bash
python3 examples/lab/lab.py
```

Input:

```bash
curl -s "http://127.0.0.1:8766/search?q=%3Cscript%3Ealert(1)%3C/script%3E"
```

Output nyata dari tes di VM ini pada 2026-12-13:

```text
<h1>Hasil cari: <script>alert(1)</script></h1><p><a href='/'>Kembali</a></p>
```

Tag script tampil mentah di respons, tanpa escape. Itu bukti reflected XSS di lab ini. Di browser, halaman yang sama akan menjalankan `alert(1)`.

Perintah penanda untuk membedakan:

```bash
curl -s "http://127.0.0.1:8766/search?q=test"
```

Output:

```text
<h1>Hasil cari: test</h1><p><a href='/'>Kembali</a></p>
```

## Langkah 4. Scan otomatis dengan dalfox dan nuclei

Untuk cakupan luas di target yang diizinkan, pakai dalfox:

```bash
dalfox url "https://app.contoh.com/search?q=test"
```

Dalfox menguji banyak konteks dan melaporkan payload yang lolos. Untuk cek cepat satu pola, template nuclei di repo ini sudah teruji:

```bash
nuclei -u http://127.0.0.1:8766 -t examples/templates/lab-reflected-xss.yaml -jsonl -o hasil.jsonl
```

Hasil nyata dari tes di VM ini pada 2026-12-13: satu temuan, template `lab-reflected-xss`, severity `info`, matched di `http://127.0.0.1:8766/search?q=XSSMARKER123`.

## Langkah 5. Tulis dampak

Dampak XSS diukur dari apa yang bisa dilakukan skrip di halaman korban:

- Reflected: butuh korban mengklik tautan. Dampak naik bila halaman punya aksi sensitif, misalnya ganti email atau transfer.
- Stored: tersimpan dan jalan ke setiap pengunjung halaman. Dampak lebih tinggi dari reflected.
- DOM: jalan lewat JavaScript di browser. Buktikan dengan melihat sumber halaman dan perilaku browser.

Contoh kalimat dampak untuk laporan: "Input di kolom cari tampil tanpa escape. Penyerang bisa membuat tautan yang menjalankan skrip di browser korban yang login, lalu melakukan aksi atas nama korban."

## Perbaikan yang disarankan

- Encode output sesuai konteks: HTML entity di isi tag, escape kutip di atribut.
- Pakai Content Security Policy sebagai lapisan tambahan, bukan pengganti encoding.
- Jangan memakai `innerHTML` untuk data dari pengguna. Pakai `textContent`.
