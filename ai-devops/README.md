# ai-devops

Skill DevOps siap pakai untuk agen coding: Docker, CI/CD, Infrastructure as Code, monitoring dan logging, serta strategi deploy. Repo ini berisi lima skill, empat template, dua catatan MCP, dan satu aplikasi demo kecil yang bisa dites tanpa Docker dan tanpa cloud.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber. Lihat `TESTED.md` untuk hasil tes yang benar-benar dijalankan di VM ini.

## Kenapa repo ini layak dibangun

DevOps adalah bagian yang paling sering dikarang oleh AI: Dockerfile yang tidak pernah di-build, pipeline yang tidak pernah jalan, dan contoh Terraform yang memakai provider tanpa state. Repo ini layak karena sumber utamanya lolos verifikasi langsung lewat API GitHub pada 13 Des 2026: semua repo ada, tidak archived, lisensi jelas, dan push terakhir kurang dari 12 bulan. Contoh di repo ini ditulis dari dokumentasi sumber tersebut, bukan dari ingatan, dan tiap contoh punya status tes yang jujur di `TESTED.md`. Yang tidak bisa dites di VM ini diberi label `untested` beserta alasannya.

Dua keputusan kurasi yang penting. Pertama, Terraform dipakai sebagai referensi dengan catatan lisensi: API GitHub melaporkan lisensinya NOASSERTION karena Terraform memakai Business Source License 1.1, bukan lisensi OSI. Implementasi IaC di repo ini memakai OpenTofu (MPL-2.0, fork terbuka dari Terraform) supaya contoh bisa dipakai tanpa masalah lisensi, dan sintaks keduanya kompatibel untuk contoh dasar di sini. Kedua, `docker/mcp` dibuang karena API GitHub mengembalikan 404, jadi tidak ada MCP Docker di repo ini.

## Mulai dalam 5 menit

1. Pilih skill yang kamu butuhkan. Daftar lengkap ada di bawah.
2. Salin folder skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/docker-build ~/.claude/skills/
cp -r skills/cicd-pipeline ~/.claude/skills/
cp -r skills/iac-terraform ~/.claude/skills/
cp -r skills/monitoring-logging ~/.claude/skills/
cp -r skills/deploy-strategy ~/.claude/skills/
```

Untuk Cursor, salin isi tiap `SKILL.md` ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

3. Jalankan aplikasi demo dan tes health endpointnya:

```bash
node examples/demo-app/server.js &
curl -s http://127.0.0.1:3000/health
```

Hasil yang benar: `{"status":"ok","uptime_seconds":...}` dengan status HTTP 200. Lalu hentikan server dengan `kill %1`.

4. Jalankan pemeriksa contoh di repo ini:

```bash
python3 examples/scripts/check-devops.py
```

Hasil yang benar: semua pemeriksaan lolos dan kode keluar 0. Angka hasil tes ada di `TESTED.md`.

5. Sebelum memakai template pipeline atau Terraform di proyek nyata, baca `templates/` dan sesuaikan nama, secret, dan target deploy dengan proyekmu. Jangan salin nama contoh ke produksi.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/docker-build` | Dockerfile multi-stage, compose dev, optimasi image, healthcheck |
| `skills/cicd-pipeline` | Alur lint, tes, build, deploy, caching, secret, template pipeline |
| `skills/iac-terraform` | Modul OpenTofu dan Terraform, state, variabel, output, contoh minimal |
| `skills/monitoring-logging` | Metrik Prometheus, dashboard Grafana, log Loki, alert, Uptime Kuma |
| `skills/deploy-strategy` | Rolling, blue-green, canary, rollback, health check |
| `templates/ci-pipeline.md` | Template pipeline sebagai dokumen, bukan file workflow |
| `templates/terraform-module.md` | Struktur modul IaC dan contoh konfigurasi |
| `templates/prometheus-alerts.md` | Konfigurasi Prometheus, aturan alert, dan dashboard |
| `templates/deployment-manifests.md` | Manifest Kubernetes untuk rolling, blue-green, dan canary |
| `examples/demo-app/` | Aplikasi Node tanpa dependensi, Dockerfile, compose, dan tes health |
| `examples/terraform-minimal/` | Konfigurasi IaC minimal tanpa provider cloud |
| `examples/monitoring/` | Konfigurasi Prometheus dan compose monitoring |
| `examples/scripts/check-devops.py` | Pemeriksa contoh dan aturan tulisan repo ini |
| `mcp/` | Catatan MCP GitHub dan MCP Terraform |

## Aturan tulisan repo ini

Semua dokumen di repo ini mengikuti aturan yang sama, tanpa kecuali:

- Tanpa karakter em dash (U+2014) dan tanpa karakter en dash (U+2013). Pakai koma, titik, titik dua, atau tanda kurung.
- Titik koma seminimal mungkin.
- Tanpa emoji.
- Bahasa lugas, tanpa kata marketing hasil generate.
- Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

Skrip `examples/scripts/check-devops.py` memeriksa aturan ini pada berkas Markdown repo ini. Bila ada satu dokumen di repo ini yang melanggar aturan di atas, itu kegagalan. Laporkan sebagai issue.

## Sumber

Sumber utama yang terverifikasi, semua dicek lewat API GitHub pada 13 Des 2026:

- `docker/compose` (Apache-2.0, 39195 stars, commit `0efe34149d01`)
- `moby/moby` (Apache-2.0, 72373 stars, commit `b006e92f1dfd`)
- `opentofu/opentofu` (MPL-2.0, 31182 stars, commit `7b2d2de40757`)
- `hashicorp/terraform` (BSL 1.1, dilaporkan NOASSERTION oleh API GitHub, 50475 stars, commit `ff79b3b490ca`), dipakai sebagai referensi saja
- `prometheus/prometheus` (Apache-2.0, 68410 stars, commit `d1b193ef8157`)
- `grafana/grafana` (AGPL-3.0, 78507 stars, commit `d7c37f0bb063`)
- `grafana/loki` (AGPL-3.0, 29638 stars, commit `5e75c5df9459`)
- `open-telemetry/opentelemetry-collector` (Apache-2.0, 7864 stars, commit `e36f0f593dca`)
- `argoproj/argo-cd` (Apache-2.0, 24800 stars, commit `1266aba1f053`)
- `helm/helm` (Apache-2.0, 30827 stars, commit `3d66be15b64b`)
- `aquasecurity/trivy` (Apache-2.0, 40176 stars, commit `775a5e4b4ce7`)
- `hadolint/hadolint` (GPL-3.0, 12577 stars, commit `4c99fc1cc39b`)
- `bridgecrewio/checkov` (Apache-2.0, 9218 stars, commit `375ed1dc5ea2`)
- `louislam/uptime-kuma` (MIT, 95469 stars, commit `345293f809d2`)
- `nektos/act` (MIT, 72925 stars, commit `9ae6f10002ba`)
- `github/github-mcp-server` (MIT, 35219 stars, commit `4a307cb0dcac`)
- `hashicorp/terraform-mcp-server` (MPL-2.0, 1565 stars, commit `90ec6aa2e64c`)
- `kubernetes/kubernetes` (Apache-2.0, 128874 stars, commit `b63bb470f728`)
- `fluxcd/flux2` (Apache-2.0, 8793 stars, commit `6aedc27d4ce7`)

Detail skor tiap sumber ada di `CURATION.md`. Hasil tes ada di `TESTED.md`.

## Lisensi

MIT untuk karya sendiri di repo ini. Lihat `LICENSE`. Atribusi sumber asli dipertahankan di `CURATION.md` dan di tiap skill. Kode contoh di repo ini ditulis sendiri dari dokumentasi sumber, bukan salinan mentah. Bila kamu menyalin kode dari repo sumber, pertahankan lisensi dan atribusi aslinya.
