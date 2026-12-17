# Hasil Tes

Tes dijalankan di VM ini pada 2026-12-13 terhadap lab di `examples/lab/lab.py`. Semua angka dan output di bawah adalah hasil nyata, bukan perkiraan.

## Tes yang dijalankan dan lolos

### Lab lokal, Python 3.12.3, tanpa dependensi

Perintah:

```bash
python3 examples/lab/lab.py
```

Lab jalan di `http://127.0.0.1:8765/`. Syntax lolos `ast.parse`.

### Reflected XSS di `/search`

Perintah:

```bash
curl -s "http://127.0.0.1:8765/search?q=%3Cscript%3Ealert(1)%3C/script%3E"
```

Hasil:

```text
<h1>Hasil cari: <script>alert(1)</script></h1><p><a href='/'>Kembali</a></p>
```

Tag script tampil mentah. Bukti reflected XSS di lab ini.

### IDOR di `/user`

Perintah:

```bash
curl -s "http://127.0.0.1:8765/user?id=1"
curl -s "http://127.0.0.1:8765/user?id=2"
```

Hasil: id 1 menampilkan Andi (akun demo) dengan saldo Rp100000. Id 2 menampilkan Budi (pengguna lain) dengan saldo Rp250000. Data pengguna lain tampil tanpa login dan tanpa cek pemilik. Bukti IDOR di lab ini.

### SSRF di `/fetch`

Perintah:

```bash
curl -s "http://127.0.0.1:8765/fetch?url=http://127.0.0.1:8765/"
```

Hasil: server mengambil halaman lab sendiri dan menampilkannya di dalam tag `pre`. Bukti SSRF di lab ini.

Perintah:

```bash
curl -s -o /dev/null -w "HTTP %{http_code}\n" "http://127.0.0.1:8765/fetch?url=http://169.254.169.254/"
```

Hasil: `HTTP 400`. Server menolak URL di luar lab. Perilaku tolak ini yang diharapkan dari perbaikan.

### Login demo di `/login`

Perintah:

```bash
curl -s -X POST -d "username=demo&password=demo1234" http://127.0.0.1:8765/login
curl -s -w " HTTP %{http_code}\n" -X POST -d "username=demo&password=salah" http://127.0.0.1:8765/login
```

Hasil: kredensial benar mengembalikan `Login berhasil`. Kredensial salah mengembalikan `Login gagal` dengan HTTP 401.

### Catatan perbaikan selama tes

Tes pertama SSRF gagal timeout karena server memakai `HTTPServer` single thread: handler menunggu respons dari server yang sama dan server tidak bisa melayani request itu. Diperbaiki dengan `ThreadingHTTPServer`, lalu tes SSRF diulang dan lolos.

## Untested

| Item | Alasan |
|---|---|
| Nuclei scan | Binary Nuclei tidak dipasang di VM ini. Perintah di skill `reporting-exploitation` ditulis dari dokumentasi resmi Nuclei. |
| OWASP ZAP baseline scan | Tidak diuji di VM ini. ZAP butuh Docker dan aplikasi yang sedang jalan. Perintah di skill ditulis dari dokumentasi resmi ZAP. |
| subfinder, httpx, ffuf | Binary ketiganya tidak dipasang di VM ini. Perintah di skill `recon-enumeration` ditulis dari dokumentasi resmi tiap tool. Contoh output ffuf di skill itu diberi label sebagai output yang diharapkan, bukan hasil nyata. |
| DVWA dan Juice Shop | Kedua aplikasi latihan tidak dijalankan di VM ini. Contoh SQLi dan auth di skill ditulis dari dokumentasi DVWA, Juice Shop, dan OWASP WSTG. |
| Template `templates/pentest-report.md` | Template diisi contoh singkat di skill `reporting-exploitation`, tapi belum dipakai untuk laporan pentest nyata. |
