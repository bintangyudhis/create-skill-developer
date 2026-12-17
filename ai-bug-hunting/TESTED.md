# Hasil Tes

Tes dijalankan di VM ini pada 2026-12-13 terhadap lab di `examples/lab/lab.py`, nuclei v3.11.1, httpx v1.13.1, dan skrip `examples/scripts/parse-findings.py`. Semua angka dan output di bawah adalah hasil nyata, bukan perkiraan.

## Tes yang dijalankan dan lolos

### Lab lokal, Python 3.12.3, tanpa dependensi

Perintah:

```bash
python3 examples/lab/lab.py
```

Lab jalan di `http://127.0.0.1:8766/`. Syntax lolos `ast.parse`.

### Reflected XSS di `/search`

Perintah:

```bash
curl -s "http://127.0.0.1:8766/search?q=%3Cscript%3Ealert(1)%3C/script%3E"
```

Hasil:

```text
<h1>Hasil cari: <script>alert(1)</script></h1><p><a href='/'>Kembali</a></p>
```

Tag script tampil mentah. Bukti reflected XSS di lab ini.

### IDOR di `/user`

Perintah:

```bash
curl -s "http://127.0.0.1:8766/user?id=1"
curl -s "http://127.0.0.1:8766/user?id=2"
```

Hasil: id 1 menampilkan Andi (akun demo) dengan saldo Rp100000. Id 2 menampilkan Budi (pengguna lain) dengan saldo Rp250000. Data pengguna lain tampil tanpa login dan tanpa cek pemilik. Bukti IDOR di lab ini.

### SSRF di `/fetch`

Perintah:

```bash
curl -s "http://127.0.0.1:8766/fetch?url=http://127.0.0.1:8766/"
```

Hasil: server mengambil halaman lab sendiri dan menampilkannya di dalam tag `pre`. Bukti SSRF di lab ini.

Perintah:

```bash
curl -s -o /dev/null -w "HTTP %{http_code}\n" "http://127.0.0.1:8766/fetch?url=http://169.254.169.254/"
```

Hasil: `HTTP 400`. Server menolak URL di luar lab. Perilaku tolak ini yang diharapkan dari perbaikan.

### Login dan auth bypass di `/login` dan `/admin`

Perintah:

```bash
curl -s -X POST -d "username=demo&password=demo1234" "http://127.0.0.1:8766/login"
```

Hasil: `HTTP 200`, halaman `Login berhasil`, dengan cookie `session=demo` dan `role=user`.

Perintah:

```bash
curl -s -o /dev/null -w "HTTP %{http_code}\n" -H "Cookie: session=demo; role=user" "http://127.0.0.1:8766/admin"
```

Hasil: `HTTP 403`. Role user ditolak dari panel admin.

Perintah:

```bash
curl -s -H "Cookie: session=demo; role=admin" "http://127.0.0.1:8766/admin"
```

Hasil:

```text
<h1>Panel admin</h1><p>Data rahasia demo: total pengguna 3.</p>
```

Mengubah cookie role menjadi admin memberi akses panel admin. Bukti privilege escalation di lab ini.

Perintah:

```bash
curl -s -o /dev/null -w "HTTP %{http_code}\n" "http://127.0.0.1:8766/dashboard"
```

Hasil: `HTTP 401`. Dashboard menolak tanpa cookie sesi. Dengan cookie `session=demo`, dashboard menampilkan `Dashboard demo`.

### httpx v1.13.1 ke lab lokal

Perintah:

```bash
httpx -u http://127.0.0.1:8766 -title -status-code -tech-detect -silent
```

Hasil:

```text
http://127.0.0.1:8766 [200] [Python:3.12.3]
```

Bentuk JSON dari tes yang sama mencatat `status_code` 200, `webserver` BaseHTTP/0.6 Python/3.12.3, dan `tech` Python:3.12.3. Biner diunduh dari release resmi projectdiscovery/httpx v1.13.1.

### Nuclei v3.11.1 ke lab lokal

Perintah:

```bash
nuclei -u http://127.0.0.1:8766 -t examples/templates/lab-reflected-xss.yaml -jsonl -o hasil.jsonl
```

Hasil: satu temuan di JSONL, template `lab-reflected-xss`, severity `info`, matched di `http://127.0.0.1:8766/search?q=XSSMARKER123`, dengan `matcher-status` true. Biner diunduh dari release resmi projectdiscovery/nuclei v3.11.1.

### Parser temuan, Python 3.12.3, tanpa dependensi

Perintah:

```bash
python3 examples/scripts/parse-findings.py hasil.jsonl
```

Hasil: `Total: 1 temuan unik`, satu temuan Lab Reflected XSS Marker severity info dengan URL dan perintah reproduksi curl. Syntax lolos `ast.parse`. Uji duplikat: dua baris JSONL yang sama menghasilkan tetap 1 temuan unik.

### Halaman platform bounty

Perintah: curl ke halaman utama dan dokumen HackerOne, Bugcrowd, dan Intigriti. Hasil: hackerone.com 200, bugcrowd.com 200, intigriti.com 200, docs.bugcrowd.com 200, docs.hackerone.com redirect, kb.intigriti.com redirect. Semua halaman hidup.

## Tes yang belum dijalankan (untested)

- subfinder, katana, dnsx, naabu, gau, ffuf, dalfox, dan ZAP: biner belum diunduh dan belum dijalankan di VM ini. Go tidak terpasang di VM ini, jadi instalasi dari source tidak bisa diuji. Perintah di skill memakai sintaks dari README resmi tiap tool, tapi belum dibuktikan jalan di VM ini.
- Template nuclei dari nuclei-templates: belum dijalankan ke target nyata. Hanya template lokal repo ini yang teruji ke lab.
- DVWA dan Juice Shop: belum dijalankan di VM ini. Direkomendasikan sebagai target latihan lokal, belum dibuktikan jalan di VM ini.
- Laporan ke program bounty nyata: belum ada. Template laporan hanya diisi contoh dari lab lokal.
