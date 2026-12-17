# Scope dan Etika

Repo ini hanya untuk bug bounty yang SAH. Baca berkas ini dulu sebelum memakai skill apa pun di repo ini.

## Yang diizinkan

- Program bug bounty resmi, misalnya HackerOne, Bugcrowd, dan Intigriti, dan hanya di dalam scope yang tertulis di program itu. Patuhi aturan program, termasuk larangan mengganggu layanan dan larangan mengakses data pengguna lain.
- Sistem yang kamu miliki sendiri, misalnya aplikasi di laptopmu atau lab lokal di `127.0.0.1`.
- Sistem dengan izin tertulis dari pemiliknya, dengan scope, waktu, dan kontak yang jelas.

## Yang dilarang

- Menguji di luar scope program. Bila target tidak ada di daftar in scope, anggap tidak diizinkan.
- Menyerang target tanpa izin, termasuk situs publik yang tidak memberi izin.
- Payload yang dibuat untuk merusak, menghapus data, atau mengganggu layanan.
- Tool pemanen kredensial atau cookie sesi, misalnya phising kit atau stealer.
- Bypass bot, CAPTCHA, atau proteksi anti otomatisasi.
- Panduan menyerang target tanpa izin, walau dibungkus sebagai "edukasi".
- Mengakses, menyalin, atau menyebarkan data pengguna lain yang terlihat selama pengujian. Bila tidak sengaja melihatnya, berhenti, hapus salinannya, dan lapor ke pemilik sistem.

## Aturan kerja

1. Tulis scope sebelum mulai: target, alamat, waktu, dan hal yang dilarang. Minta persetujuan tertulis bila target bukan milikmu.
2. Uji di lab sendiri dulu. Semua contoh di repo ini memakai lab lokal `127.0.0.1` atau target latihan resmi seperti OWASP Juice Shop dan DVWA yang dijalankan di mesin sendiri.
3. Buktikan temuan tanpa merusak. Pakai pembuktian baca saja, misalnya satu baris yang bocor atau satu respons yang membedakan. Jangan dump seluruh tabel, jangan hapus atau ubah data, jangan menjalankan perintah yang menulis ke sistem target.
4. Simpan bukti secukupnya: request, respons, dan tangkapan layar yang dipotong ke bagian relevan. Jangan simpan data pribadi pengguna lain.
5. Lapor lewat jalur resmi pemilik sistem atau program bounty. Jangan umumkan temuan sebelum pemilik memberi izin.
6. Bila sebuah sumber di repo ini ternyata mengarah ke hal terlarang, buang sumber itu dan catat di `CURATION.md`.

## Bila ragu

Bila kamu tidak yakin punya izin, anggap kamu TIDAK punya izin. Tanyakan dulu ke pemilik sistem atau ke tim program. Tidak ada temuan yang layak dikejar dengan melanggar aturan ini.
