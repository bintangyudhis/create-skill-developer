# Hasil Tes

Semua tes di bawah ini benar-benar dijalankan di VM ini pada 13 Des 2026. Yang belum diuji diberi label `untested` beserta alasannya.

## 1. Skrip pemeriksa contoh

Perintah yang dijalankan:

```bash
python3 examples/scripts/check-devops.py
```

Hasil: 70 pemeriksaan lolos, 0 gagal, kode keluar 0. Yang diperiksa: tanpa em dash, en dash, dan emoji di 17 berkas Markdown, Dockerfile multi-stage dengan HEALTHCHECK dan USER non-root, compose dan konfigurasi Prometheus yang valid YAML, aturan alert ServiceDown, template pipeline dengan job test, build, scan, dan deploy, konfigurasi Terraform minimal tanpa provider cloud, endpoint health dan metrics di server demo, dan manifest Kubernetes yang valid YAML.

## 2. Aplikasi demo

Perintah yang dijalankan:

```bash
node examples/demo-app/server.js &
curl -s http://127.0.0.1:3000/health
curl -s http://127.0.0.1:3000/metrics
curl -s http://127.0.0.1:3000/
```

Hasil:

| Endpoint | Hasil |
|---|---|
| `GET /health` | HTTP 200, body `{"status":"ok","uptime_seconds":0}` |
| `GET /metrics` | HTTP 200, teks Prometheus, baris `http_requests_total 2` setelah dua request sebelumnya |
| `GET /` | HTTP 200, body `demo-app ok` |

Server memakai Node 24 tanpa dependensi. `node --check` pada `server.js` lolos.

## 3. Validasi YAML

Perintah yang dijalankan: parse keempat berkas YAML dengan PyYAML.

Hasil: `examples/demo-app/compose.yaml`, `examples/monitoring/prometheus.yml`, `examples/monitoring/alert-rules.yml`, dan `examples/monitoring/compose.monitoring.yaml` semuanya valid dan strukturnya sesuai, termasuk healthcheck di compose demo dan job `demo-app` di Prometheus.

## 4. Aturan tulisan repo

Pemeriksaan langsung pada semua berkas Markdown, Python, JavaScript, HCL, dan YAML di repo ini:

| Pemeriksaan | Hasil |
|---|---|
| Karakter em dash (U+2014) | 0 di semua berkas. Skrip memakai escape `\u2014`, bukan karakter aslinya. |
| Karakter en dash (U+2013) | 0 di semua berkas. Skrip memakai escape `\u2013`, bukan karakter aslinya. |
| Emoji | 0 di semua berkas. |
| Titik koma di prosa Markdown | 0 di semua berkas Markdown. |

Catatan: saat penulisan awal, skrip pemeriksa sempat berisi karakter en dash literal di baris 46 dan pemisah baris U+2028 di baris 45. Keduanya sudah diganti dengan escape dan dites ulang 0 temuan.

## 5. Pemeriksaan secret

Perintah yang dijalankan: grep pola token GitHub, kunci AWS, dan kata sandi tertulis di semua berkas repo.

Hasil: 0 temuan. Tidak ada secret di commit.

## 6. Verifikasi sumber

Perintah yang dijalankan: cek 21 repo lewat API GitHub memakai token dari credential store VM.

Hasil: 20 repo lolos (ada, tidak archived, lisensi jelas, push terakhir kurang dari 12 bulan). Satu repo dibuang, `docker/mcp`, karena API mengembalikan 404. Terraform dicatat dengan lisensi BSL 1.1 karena API melaporkan NOASSERTION. Rincian lengkap ada di `CURATION.md`.

## Untested

| Item | Alasan |
|---|---|
| Build Docker dan `docker compose up` untuk aplikasi demo | Docker tidak ada di VM ini. Dockerfile dan compose hanya diperiksa strukturnya oleh skrip repo ini. |
| Hadolint dan Trivy | Tidak ada di VM ini. Perintahnya ditulis dari dokumentasi resmi kedua tool. |
| `tofu init`, `tofu plan`, dan `tofu apply` pada contoh minimal | Terraform dan OpenTofu tidak ada di VM ini. Konfigurasi hanya diperiksa strukturnya. |
| Checkov | Tidak ada di VM ini. |
| Template pipeline CI | Tidak ada runner CI di VM ini. Isi YAML-nya diperiksa strukturnya oleh skrip repo ini. |
| Stack monitoring Prometheus dan Grafana | Docker tidak ada di VM ini. Berkas YAML-nya divalidasi dengan PyYAML. |
| Manifest Kubernetes rolling, blue-green, dan canary | Tidak ada cluster Kubernetes di VM ini. Manifest diperiksa strukturnya sebagai YAML. |
| Perintah `claude mcp add` untuk MCP GitHub dan MCP Terraform | Tidak ada instalasi Claude Code di VM ini. Perintah mengikuti README resmi kedua repo. |
| Pemasangan skill ke Claude Code dan Cursor | Tidak ada instalasi Claude Code atau Cursor di VM ini. Langkah di `setup.md` mengikuti pola yang sama dengan repo saudara di program ini. |
