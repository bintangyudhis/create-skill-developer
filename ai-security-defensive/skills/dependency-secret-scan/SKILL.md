---
name: dependency-secret-scan
description: Pindai dependensi dan secret yang ter-commit di repo yang kamu miliki, lalu perbaiki temuannya. Pakai saat menambah dependensi baru, sebelum deploy, dan saat memeriksa riwayat git untuk token atau kunci yang bocor.
---

# Dependency dan Secret Scanning

Dua pekerjaan berbeda yang sering dicampur. Dependensi yang rentan diperbaiki dengan upgrade. Secret yang ter-commit diperbaiki dengan revoke, bukan dengan menghapus commit.

Sumber tool terverifikasi lewat API GitHub pada 2026-12-12, lihat `CURATION.md`.

## 1. Scan dependensi

### Python: pip-audit

```bash
pip install pip-audit
pip-audit -r requirements.txt
```

### Contoh input ke output

Input: `requirements.txt` berisi `requests==2.25.1`.

Output nyata dari tes di repo ini:

```text
requests 2.25.1  PYSEC-2026-2275  2.33.0
requests 2.25.1  PYSEC-2026-1873  2.32.0
urllib3   1.26.20 PYSEC-2026-1999  2.5.0
idna      2.10    PYSEC-2024-60    3.7
```

Kolomnya: paket, versi terpasang, ID kerentanan, versi aman minimal. Perintah perbaikan:

```bash
pip install "requests>=2.33.0"
```

Lalu jalankan `pip-audit` lagi dan pastikan daftar kosong.

### Node: npm audit

```bash
npm audit
```

Perbaiki yang punya upgrade aman:

```bash
npm audit fix
```

Jangan pakai `npm audit fix --force` tanpa membaca dulu, karena flag itu menaikkan major version dan bisa merusak kode.

### Container dan SBOM: Trivy, Grype, Syft

Trivy memindai filesystem, image, dan lockfile:

```bash
trivy fs --scanners vuln .
trivy image nama-image:tag
```

Syft membuat SBOM, Grype memindai SBOM itu:

```bash
syft . -o spdx-json > sbom.json
grype sbom:sbom.json
```

Untuk proyek Java, OWASP Dependency-Check memindai dependensi Maven dan Gradle:

```bash
dependency-check --scan . --format HTML
```

Untuk menilai kesehatan supply chain repo open source sebelum mengadopsi dependensi baru, pakai OpenSSF Scorecard:

```bash
scorecard --repo=github.com/pemilik/nama-repo
```

### Cara memilah hasil

1. Perbaiki dulu temuan `critical` dan `high` yang paketnya benar-benar dipakai di jalur yang bisa dijangkau.
2. Temuan pada dependensi dev atau paket yang tidak pernah diimpor masuk antrean, bukan antrean darurat.
3. Bila tidak ada upgrade aman, catat mitigasi sementara dan tanggal tinjau ulang. Jangan sembunyikan temuan.
4. Cek nama paket baru sebelum memasang: paket yang namanya mirip paket populer tapi bukan yang asli adalah typosquatting. Lihat jumlah download dan maintainer di registry resmi.

## 2. Scan secret

### Gitleaks

Gitleaks memindai repo dan riwayat git untuk token, kunci API, dan private key.

```bash
gitleaks detect --source . -v
```

Untuk memeriksa seluruh riwayat:

```bash
gitleaks detect --source . --log-opts=--all -v
```

### Contoh input ke output

Input: file berisi token GitHub palsu untuk latihan, `examples/fixture/secret.py`.

Output nyata dari tes di repo ini, Gitleaks 8.30.1:

```text
scanned ~545 bytes (545 bytes) in 222ms
leaks found: 2
```

Dua temuan pada satu token palsu karena dua rule berbeda mengenali pola yang sama. Itu normal. Yang penting, token dikenali dan dilaporkan.

Catatan penting dari tes: token palsu yang seluruh karakternya sama, misalnya `ghp_` diikuti 36 huruf `A`, TIDAK terdeteksi karena entropinya terlalu rendah. Secret asli punya karakter acak, jadi tetap terdeteksi. Jangan menilai gitleaks lolos hanya dari satu contoh palsu yang terlalu sederhana.

### TruffleHog

TruffleHog juga memverifikasi apakah secret yang ditemukan masih aktif, dan memindai riwayat git secara mendalam.

```bash
trufflehog git file://. --only-verified
```

Flag `--only-verified` mengurangi noise karena hanya menampilkan secret yang terbukti masih hidup. Hasil verifikasi adalah bukti kuat untuk segera revoke.

## 3. Bila secret sudah ter-commit

1. **Revoke dulu.** Hapus token di dashboard penyedia dan buat yang baru. Menghapus commit tanpa revoke tidak menutup akses.
2. **Ganti di semua tempat pemakaian.** Env server, CI, dan lokal.
3. **Bersihkan riwayat.** Pakai `git filter-repo` atau BFG Repo-Cleaner, lalu force push. Beri tahu semua yang sudah clone repo untuk clone ulang.
4. **Periksa pemakaian.** Cek log penyedia untuk pemakaian mencurigakan selama secret itu hidup.

## 4. Pencegahan

- `.gitignore` berisi `.env`, `.env.*` kecuali `.env.example`, dan folder kunci.
- `.env.example` hanya berisi nilai dummy, tanpa secret asli.
- Pre-commit hook dengan gitleaks supaya secret tertahan sebelum commit. Contoh ada di `templates/ci-security.yml`.
- Secret runtime tinggal di env platform, misalnya Vercel atau server, bukan di kode, README, atau file workflow.
- Secret tidak boleh ada di variabel `NEXT_PUBLIC_*` karena variabel itu terkirim ke browser.
