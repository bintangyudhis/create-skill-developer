---
name: auth-bypass
description: Uji kelemahan autentikasi dan sesi di lab sendiri dengan akun demo milikmu. Pakai saat perlu memeriksa login, penguncian akun, token sesi, dan reset password, tanpa tool brute force dan tanpa menyerang akun orang lain.
---

# Auth Bypass dari Sudut Penyerang

Kelemahan auth yang umum: kredensial default, login tanpa batas percobaan, sesi yang bisa ditebak, dan reset password yang tidak memeriksa pemilik.

Batas: hanya akun demo milikmu di lab sendiri. Jangan tebak password akun orang lain, jangan pakai tool brute force, dan jangan bypass login produksi.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: OWASP WSTG, OWASP CheatSheetSeries, dan OWASP ASVS.

## Yang diuji

1. Kredensial default dan akun demo yang tertinggal di aplikasi.
2. Pesan error login: apakah membedakan username salah dan password salah.
3. Batas percobaan login dan penguncian sementara.
4. Sesi: apakah token sesi acak, apakah sesi lama mati setelah logout dan ganti password.
5. Reset password: apakah token reset bisa ditebak dan apakah link reset memeriksa pemilik akun.

## Contoh input ke output nyata di lab repo ini

Jalankan lab dulu:

```bash
python3 examples/lab/lab.py
```

Login benar:

```bash
curl -s -X POST -d "username=demo&password=demo1234" http://127.0.0.1:8765/login
```

Output nyata dari tes di VM ini pada 2026-12-13:

```text
<h1>Login berhasil</h1><p>Selamat datang, demo.</p>
```

Login salah:

```bash
curl -s -w " HTTP %{http_code}\n" -X POST -d "username=demo&password=salah" http://127.0.0.1:8765/login
```

Output nyata:

```text
<h1>Login gagal</h1><p><a href='/login'>Coba lagi</a></p> HTTP 401
```

Lab ini memakai satu akun demo dengan password yang tertulis di halaman login. Itu sengaja, supaya latihan bisa jalan. Di aplikasi nyata, kredensial demo seperti ini adalah temuan.

## Uji yang bisa dilakukan di Juice Shop lokal

- Coba login dengan kredensial default yang tertulis di dokumentasi Juice Shop, lalu catat mana yang masih aktif.
- Coba masuk ke halaman admin tanpa login, lalu dengan akun biasa.
- Catat apakah pesan error login membedakan username dan password.

Juice Shop tidak dijalankan di VM ini, lihat `TESTED.md`. Langkah di atas ditulis dari dokumentasi Juice Shop dan OWASP WSTG.

## Rekomendasi perbaikan

- Hapus akun demo dan kredensial default sebelum rilis.
- Pesan error login harus sama untuk username salah dan password salah.
- Batasi percobaan login, misalnya 5 kali lalu kunci sementara, dan catat di log.
- Token sesi harus acak dan panjang, dibuat ulang setelah login, dan dimatikan setelah logout.
- Token reset password harus acak, sekali pakai, dan kedaluwarsa cepat.

## Batas

- Tool brute force seperti Hydra tidak dipakai di repo ini. Repo resminya archived, lihat `CURATION.md`. Tanpa tool itu pun, kelemahan logika auth bisa dibuktikan manual.
- Jangan menguji batas login di sistem orang lain. Percobaan berulang bisa mengunci akun pengguna asli.
- Jangan menyimpan atau membagikan password yang berhasil ditebak di lab yang berisi data nyata.
