# Hasil Tes

Tes dijalankan di VM ini pada 2026-12-12 dan 2026-12-13 terhadap fixture di `examples/fixture/`. Semua angka di bawah adalah hasil nyata, bukan perkiraan.

## Tes yang dijalankan dan lolos

### Semgrep 1.189.0

Perintah:

```bash
semgrep --config auto --json examples/fixture/app.py
```

Hasil: 1 temuan.

```text
- python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query line 6 ERROR
```

Temuan ada pada fungsi `get_user_unsafe` yang merangkai query dari string. Fungsi `get_user_safe` yang memakai query berparameter tidak kena temuan. Catatan instalasi: pip sempat diblokir PEP 668, pasang dengan `pip install --user --break-system-packages semgrep`, lalu jalan dengan `PATH` dan `PYTHONPATH` menunjuk `~/.local`.

### Gitleaks 8.30.1

Perintah:

```bash
gitleaks detect --source examples/fixture --no-git -v
```

Hasil: `leaks found: 2` pada token GitHub palsu di `secret.py`. Dua temuan pada satu token karena dua rule berbeda mengenali pola yang sama.

Catatan penting: token palsu yang seluruh karakternya sama, misalnya `ghp_` diikuti 36 huruf `A`, TIDAK terdeteksi karena entropinya terlalu rendah. Secret asli punya karakter acak, jadi tetap terdeteksi. Jangan menilai gitleaks lolos hanya dari satu contoh palsu yang terlalu sederhana.

### pip-audit

Perintah:

```bash
pip-audit -r examples/fixture/requirements.txt
```

Hasil: temuan nyata pada `requirements.txt` berisi Django 2.2 dan requests 2.25.1. Contoh baris hasil:

```text
requests 2.25.1  PYSEC-2026-2275  2.33.0
requests 2.25.1  PYSEC-2026-1873  2.32.0
urllib3   1.26.20 PYSEC-2026-1999  2.5.0
idna      2.10    PYSEC-2024-60    3.7
```

Kolom terakhir adalah versi aman minimal.

### Trivy 0.77.0

Perintah:

```bash
trivy fs --scanners vuln examples/fixture
```

Hasil: 47 kerentanan pada `requirements.txt`, dengan rincian 6 CRITICAL, 16 HIGH, 21 MEDIUM, 4 LOW. Contoh:

```text
CVE-2019-14234 CRITICAL Django 2.2 -> fixed 1.11.23, 2.1.11, 2.2.4
CVE-2022-28346 CRITICAL Django 2.2 -> fixed 2.2.28, 3.2.13, 4.0.4
CVE-2025-64459 CRITICAL Django 2.2 -> fixed 5.2.8, 5.1.14, 4.2.26
```

Unduhan database kerentanan pertama berukuran 148 MB dan butuh sekitar 2 menit. Jalankan sekali sampai selesai sebelum menilai Trivy lambat.

## Untested

| Item | Alasan |
|---|---|
| OWASP ZAP baseline scan | Tidak diuji di VM ini. ZAP butuh aplikasi yang sedang jalan plus Docker, dan tidak ada aplikasi contoh yang dijalankan untuk scan ini. Perintah di skill `sast-dast` ditulis dari dokumentasi resmi ZAP. |
| Nuclei scan | Binary Nuclei tidak dipasang di VM ini. Perintah di skill ditulis dari dokumentasi resmi Nuclei. |
| CodeQL scan | Tidak diuji di VM ini. CodeQL berat dan butuh build atau action GitHub. Perintah di skill dan template ditulis dari dokumentasi resmi CodeQL. |
| TruffleHog `--only-verified` | Binary tidak dipasang di VM ini. Perintah di skill ditulis dari dokumentasi resmi TruffleHog. |
| Grype, Syft, Dependency-Check, Scorecard | Binary tidak dipasang di VM ini. Perintah di skill ditulis dari dokumentasi resmi tiap tool. |
| Perintah `claude mcp add github` di `mcp/github-mcp-server.md` | Claude Code tidak dipasang di VM ini. Perintah ditulis dari README repo github-mcp-server. |
| Template `templates/ci-security.yml` | Template tidak dijalankan di GitHub Actions. Repo ini di-push dengan token tanpa scope `workflow`, jadi workflow tidak bisa diuji lewat push ke repo ini. |
| Contoh rate limit di skill `hardening` | Potongan kode hanya contoh logika, tidak dijalankan sebagai server. |

## Catatan VM

VM sempat restart di tengah pekerjaan pada 2026-12-12 malam, folder `/tmp` terhapus dan binary gitleaks dan trivy yang disimpan di sana hilang. Binary diunduh ulang ke folder persisten dan tes diulang dari awal. Hasil di atas berasal dari tes ulang setelah restart.
