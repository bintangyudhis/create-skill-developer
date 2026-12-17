---
name: scope-reading
description: Baca scope program bug bounty di HackerOne, Bugcrowd, dan Intigriti, tentukan apa yang masuk scope dan apa yang dilarang, dan pilih program yang cocok. Pakai sebelum mulai menguji target apa pun, dan saat ragu apakah satu domain, fitur, atau teknik masih diizinkan.
---

# Membaca Scope Program Bug Bounty

Scope adalah kontrak. Isinya menentukan target mana yang boleh diuji, teknik mana yang dilarang, dan hadiah seperti apa yang dibayar. Menguji di luar scope sama dengan menguji tanpa izin.

Batas: skill ini hanya membaca dan menafsirkan halaman program. Bila halaman program tidak jelas, tanya tim program lewat jalur resmi. Jangan menafsirkan keraguan sebagai izin.

Sumber rujukan: halaman program HackerOne, Bugcrowd, dan Intigriti, dicek hidup pada 2026-12-13, lihat `CURATION.md`.

## Bagian yang dibaca di halaman program

1. In scope: daftar domain, aplikasi mobile, API, dan aset yang boleh diuji. Tulis daftar ini ke catatanmu sebelum mulai.
2. Out of scope: daftar yang dilarang walau terlihat menarik. Subdomain yang tidak ada di daftar in scope dianggap out of scope.
3. Safe harbor: pernyataan bahwa program tidak menuntut peneliti yang patuh aturan. Bila tidak ada safe harbor, risikonya lebih tinggi.
4. Aturan pengujian: larangan umum seperti dilarang mengganggu layanan, dilarang mengakses data pengguna lain, dilarang memakai tool otomatis yang berat.
5. Jenis celah yang dibayar dan yang tidak dibayar: contohnya self-XSS dan laporan tanpa dampak sering tidak dibayar.
6. Hadiah: kisaran hadiah per severity dan cara pembayaran.

## Contoh membaca scope

Program menulis: "In scope: *.contoh.com, kecuali status.contoh.com. Out of scope: serangan DDoS, spam, dan social engineering."

Artinya:

- Boleh: semua subdomain contoh.com kecuali status.contoh.com.
- Dilarang: status.contoh.com, serangan DDoS, spam, dan social engineering.
- Bila menemukan celah di status.contoh.com, jangan diuji dan jangan dilaporkan sebagai temuan program ini.

## Cara memilih program

Pilih program dengan cara ini:

- Scope jelas dan tertulis lengkap. Program yang scopenya kabur membuang waktu triase.
- Ada safe harbor dan aturan yang masuk akal. Ini tanda program dikelola dengan serius.
- Hadiah sebanding dengan usaha. Program tanpa hadiah tetap layak bila tujuannya belajar dan membangun reputasi, tapi jangan berharap bayaran.
- Respons triase aktif. Lihat waktu respons di halaman program atau di profil publiknya. Program yang tidak membalas laporan selama berbulan-bulan tidak layak dikejar.
- Teknologi yang kamu kuasai. Program aplikasi web cocok untuk skill di repo ini. Program mobile atau blockchain butuh skill lain.

## Hal yang hampir selalu dilarang

- Mengganggu layanan: DDoS, request berulang yang membebani server, dan penghapusan data.
- Mengakses data pengguna lain: membaca, menyalin, atau menyebarkan data akun lain.
- Social engineering: menipu karyawan atau pengguna untuk memberi akses.
- Serangan fisik dan serangan ke karyawan program.
- Memakai celah untuk keuntungan di luar hadiah program, misalnya memeras pemilik program.

## Bila ragu tentang scope

- Tanya lewat jalur resmi program sebelum menguji. Simpan jawabannya sebagai bukti izin.
- Uji di lab sendiri dulu sampai yakin tekniknya aman dan tidak merusak.
- Bila satu domain tidak ada di daftar in scope, anggap out of scope. Jangan menguji dengan alasan domain itu "mungkin" masuk.
- Bila program berubah scopenya di tengah pengujian, ikuti scope terbaru dan hentikan pengujian di aset yang keluar scope.

## Platform yang dirujuk

- HackerOne: https://www.hackerone.com/, dokumen di https://docs.hackerone.com/
- Bugcrowd: https://www.bugcrowd.com/, dokumen di https://docs.bugcrowd.com/
- Intigriti: https://www.intigriti.com/, dokumen di https://kb.intigriti.com/

Ketiga situs dicek hidup pada 2026-12-13. HackerOne dan Intigriti membalas redirect di halaman dokumennya, Bugcrowd membalas 200 langsung. Isi scope selalu dibaca di halaman program itu sendiri, bukan dari ringkasan pihak ketiga.
