---
name: sast-dast
description: Jalankan SAST dan DAST open source di proyek yang kamu miliki dan baca hasilnya. Pakai saat perlu memindai kode statis dengan Semgrep atau CodeQL, menguji aplikasi yang sedang jalan dengan OWASP ZAP atau Nuclei, dan memilah hasil scan menjadi temuan yang bisa diperbaiki.
---

# SAST dan DAST

SAST membaca kode tanpa menjalankannya. DAST menguji aplikasi yang sedang jalan. Keduanya saling melengkapi, tidak saling mengganti.

Sumber tool terverifikasi lewat API GitHub pada 2026-12-12, lihat `CURATION.md`.

## SAST: Semgrep

Semgrep memindai banyak bahasa dengan ruleset komunitas. Cocok untuk cek cepat di laptop dan di CI.

Pasang:

```bash
pip install semgrep
```

Jalankan pada satu folder:

```bash
semgrep --config auto .
```

### Contoh input ke output

Input: `examples/fixture/app.py` berisi query yang dirangkai dari string.

```bash
semgrep --config auto --json examples/fixture/app.py
```

Output nyata dari tes di repo ini, Semgrep 1.189.0:

```text
findings: 1
 - python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query line 6 ERROR
```

Artinya satu temuan error di baris 6, query mentah yang tidak aman. Perbaiki dengan query berparameter, lalu scan ulang sampai temuan hilang. Keluaran JSON cocok untuk CI karena bisa dihitung jumlahnya dan digagalkan bila temuan error muncul.

Aturan praktis:

- Jalankan `--config auto` dulu untuk gambaran umum.
- Di CI, pin ruleset atau config yang dipakai supaya hasil stabil antar run.
- Satu temuan tanpa jalur input dari pengguna belum tentu bisa dieksploitasi. Baca kodenya sebelum menaikkan prioritas.

## SAST: CodeQL

CodeQL dari GitHub menganalisis aliran data dan menemukan celah seperti SQL injection dan XSS dengan jejak aliran yang jelas. Cocok untuk audit mendalam, bukan cek cepat.

Jalankan lewat GitHub Actions di repo target dengan action resmi `github/codeql-action`, atau lewat CLI `codeql` di lokal. Hasilnya muncul sebagai code scanning alert di tab Security repo. Lihat `templates/ci-security.yml` untuk contoh job CodeQL.

Catatan: CodeQL berat dan lambat dibanding Semgrep. Pakai Semgrep untuk tiap commit, CodeQL untuk jadwal mingguan atau sebelum rilis.

## DAST: OWASP ZAP

ZAP menguji aplikasi yang sedang jalan lewat proxy dan spider. Cocok untuk menemukan header hilang, cookie tidak aman, dan halaman error yang bocor.

Jalankan baseline scan pada aplikasi lokal yang sedang jalan:

```bash
docker run --rm -v $(pwd):/zap/wrk:rw ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py -t http://localhost:3000 -r zap-report.html
```

Baca laporan HTML: tiap alert berisi URL, bukti request dan response, risiko, dan perbaikan. Mulai dari alert risiko High dan Medium. Alert Low dan Informational biasanya hanya catatan hardening.

Aturan praktis:

- Hanya scan aplikasi yang kamu miliki dan yang sedang jalan di lokal atau staging.
- Jangan jalankan active scan pada produksi. Active scan mengirim payload serangan dan bisa merusak data.
- ZAP menemukan gejala di permukaan, bukan akar di kode. Lacak tiap alert ke baris kode sebelum memperbaiki.

## DAST: Nuclei

Nuclei memindai dengan template komunitas untuk CVE, misconfig, dan panel admin yang terekspos.

```bash
nuclei -u http://localhost:3000
```

Perbarui template dulu sebelum scan:

```bash
nuclei -update-templates
```

Baca hasil per template: tiap baris berisi severity, nama template, dan URL yang kena. Template `exposed-panels` dan `misconfiguration` sering memberi temuan yang bisa langsung diperbaiki. Template CVE hanya relevan bila versi software di server memang cocok.

## Cara memilah hasil

1. Kelompokkan temuan per lokasi dan akar penyebab, bukan per tool. Satu celah bisa muncul di Semgrep dan ZAP sekaligus.
2. Buang temuan tanpa jalur input nyata. Tandai alasannya, jangan diam-diam.
3. Urutkan: bisa dieksploitasi tanpa login dulu, lalu yang butuh login, lalu hardening.
4. Perbaiki, lalu scan ulang dengan perintah yang sama dan catat jumlah temuan sebelum dan sesudah.

## Batas

- Scan SAST dan DAST tidak membuktikan aplikasi aman. Keduanya hanya menemukan pola yang dikenal.
- Jangan scan target yang bukan milikmu. DAST pada target orang lain adalah serangan, bukan tes.
- Hasil scan berisi lokasi celah. Jangan kirim laporan mentah ke pihak luar.
