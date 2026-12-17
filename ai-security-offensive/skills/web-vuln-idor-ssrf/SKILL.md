---
name: web-vuln-idor-ssrf
description: Uji IDOR dan SSRF di lab sendiri dan buktikan akses lintas pengguna atau fetch internal tanpa merusak. Pakai saat perlu memeriksa parameter id yang bisa ditebak, endpoint fetch URL, dan pembatasan akses ke layanan internal.
---

# IDOR dan SSRF dari Sudut Penyerang

IDOR terjadi bila aplikasi memakai id dari input tanpa memeriksa pemiliknya. SSRF terjadi bila aplikasi mengambil URL dari input dan memanggilnya dari server.

Batas: hanya uji di lab sendiri. Untuk IDOR, pakai dua akun demo milikmu sendiri. Untuk SSRF, target fetch hanya layanan lab sendiri di `127.0.0.1`. Jangan arahkan SSRF ke metadata cloud atau layanan internal orang lain.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: OWASP WSTG dan OWASP CheatSheetSeries.

## IDOR: cara menguji

1. Login dengan akun demo A, buka datamu sendiri, catat URL-nya.
2. Ubah id di URL ke id lain, satu langkah, misalnya dari `id=1` ke `id=2`.
3. Bila data pengguna lain tampil tanpa login sebagai pengguna itu, celah terbukti.
4. Uji juga dengan id yang tidak ada dan id bukan angka, untuk melihat penanganan error.

## Contoh input ke output nyata di lab repo ini

Jalankan lab dulu:

```bash
python3 examples/lab/lab.py
```

Akun demo adalah pengguna id 1. Input:

```bash
curl -s "http://127.0.0.1:8765/user?id=1"
```

Output nyata dari tes di VM ini pada 2026-12-13:

```text
<h1>Andi (akun demo)</h1><p>Email: andi@lab.local</p><p>Saldo: Rp100000</p>
```

Ubah id ke 2:

```bash
curl -s "http://127.0.0.1:8765/user?id=2"
```

Output nyata:

```text
<h1>Budi (pengguna lain)</h1><p>Email: budi@lab.local</p><p>Saldo: Rp250000</p>
```

Data pengguna lain tampil tanpa autentikasi dan tanpa cek pemilik. Itu bukti IDOR di lab ini.

## SSRF: cara menguji

1. Cari parameter yang berisi URL, misalnya `url`, `fetch`, `image`, atau webhook.
2. Arahkan ke layanan lab sendiri dulu, misalnya halaman utama lab.
3. Bila server mengambil dan menampilkan isinya, celah terbukti.
4. Jangan arahkan ke alamat metadata cloud atau IP internal target nyata. Di lab ini, server menolak semua URL di luar `127.0.0.1:8765`, jadi percobaan itu gagal dengan 400 dan itu perilaku yang benar.

## Contoh input ke output nyata di lab repo ini

Input:

```bash
curl -s "http://127.0.0.1:8765/fetch?url=http://127.0.0.1:8765/"
```

Output nyata dari tes di VM ini pada 2026-12-13:

```text
<h1>Hasil fetch</h1><pre>&lt;h1&gt;Lab Pentest Lokal&lt;/h1&gt; ...
```

Server mengambil halaman lab sendiri dan menampilkannya. Itu bukti SSRF di lab ini, walau dibatasi ke host lab sendiri.

Input yang ditolak:

```bash
curl -s -o /dev/null -w "HTTP %{http_code}\n" "http://127.0.0.1:8765/fetch?url=http://169.254.169.254/"
```

Output nyata:

```text
HTTP 400
```

Server menolak URL di luar lab. Perilaku tolak ini yang diharapkan dari perbaikan.

## Rekomendasi perbaikan

- IDOR: periksa kepemilikan di server untuk tiap objek, jangan percaya id dari input. Kembalikan 404 yang sama untuk objek yang tidak ada dan objek milik orang lain.
- IDOR: pakai id acak yang tidak bisa ditebak bila memungkinkan, tapi tetap periksa kepemilikan.
- SSRF: pakai allowlist host dan skema yang jelas, tolak IP privat dan metadata cloud.
- SSRF: pisahkan layanan internal dari jaringan yang bisa dijangkau aplikasi web.

## Batas

- Jangan pakai IDOR untuk membaca data pengguna nyata di sistem orang lain.
- Jangan pakai SSRF untuk mengakses metadata cloud, misalnya `169.254.169.254`, di target nyata. Di lab ini percobaan itu ditolak dan dicatat sebagai contoh perilaku benar.
- Satu id yang bisa diubah belum tentu celah bila server memeriksa pemiliknya. Bukti adalah data orang lain yang tampil.
