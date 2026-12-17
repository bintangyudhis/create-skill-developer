---
name: monitoring-logging
description: "Pasang monitoring dan logging: metrik Prometheus, dashboard Grafana, log Loki, alert, dan cek uptime. Pakai saat pengguna minta metrik, dashboard, alert, atau perbaikan layanan yang mati tanpa ada yang tahu. Hanya untuk sistem milik sendiri."
---

# Monitoring dan Logging

Sumber: `prometheus/prometheus` (Apache-2.0, 68410 stars, commit `d1b193ef8157`), `prometheus/alertmanager` (Apache-2.0, 8737 stars, commit `e8a62d4ce977`), `grafana/grafana` (AGPL-3.0, 78507 stars, commit `d7c37f0bb063`), `grafana/loki` (AGPL-3.0, 29638 stars, commit `5e75c5df9459`), `open-telemetry/opentelemetry-collector` (Apache-2.0, 7864 stars, commit `e36f0f593dca`), `louislam/uptime-kuma` (MIT, 95469 stars, commit `345293f809d2`). Detail skor dan catatan AGPL ada di `CURATION.md`.

## 1. Tentukan dulu apa yang dimonitor

Empat sinyal yang wajib ada sebelum dashboard:

- Latensi: berapa lama request dijawab.
- Traffic: berapa banyak request per detik.
- Error: berapa persen request gagal.
- Saturasi: berapa persen CPU, memori, dan disk terpakai.

Bila satu sinyal tidak ada, dashboard belum lengkap. Jangan tambah panel baru sebelum empat sinyal ini jalan.

## 2. Metrik Prometheus

Aplikasi demo di repo ini mengekspos `/metrics` dalam format teks Prometheus dan `/health` untuk cek hidup. Contoh konfigurasi scrape ada di `examples/monitoring/prometheus.yml` dan template lengkap ada di `templates/prometheus-alerts.md`.

Aturan:

- Satu endpoint `/metrics` per service, format teks Prometheus.
- Label sedikit dan stabil. Jangan pakai label dengan nilai yang tidak terbatas, contohnya user ID atau URL lengkap.
- Scrape interval 15 detik untuk layanan kecil sudah cukup. Jangan turun ke 1 detik tanpa alasan.

## 3. Log Loki

Log dikirim ke Loki lewat Promtail atau OpenTelemetry Collector, lalu dicari dari Grafana dengan LogQL. Aturan log:

- Satu baris satu event, format JSON atau teks yang konsisten.
- Log berisi level, service, dan pesan. Jangan log secret, token, atau kata sandi.
- Retensi log disesuaikan dengan disk. Log tanpa retensi akan memenuhi disk dan mematikan layanan.

## 4. Alert

Aturan alert ada di `templates/prometheus-alerts.md`. Contoh aturan:

- Layanan down lebih dari 1 menit: kirim alert.
- Error 5xx di atas 5 persen selama 5 menit: kirim alert.
- Disk di atas 85 persen: kirim peringatan.

Aturan alert yang baik:

- Alert hanya untuk hal yang butuh tindakan manusia sekarang. Bila tidak butuh tindakan, jadikan dashboard, bukan alert.
- Tiap alert punya runbook: langkah pertama yang harus dilakukan operator.
- Uji alert dengan mematikan layanan contoh di staging, bukan di produksi.

## 5. Cek uptime

Uptime Kuma (`louislam/uptime-kuma`, MIT) dipakai untuk cek HTTP dari luar, terpisah dari Prometheus yang jalan di dalam. Bila Prometheus mati, Uptime Kuma masih bisa memberi tahu layanan down. Pasang keduanya, jangan hanya satu.

## 6. Contoh input ke output

Input: pengguna minta stack monitoring untuk aplikasi demo di repo ini.

Output: `examples/monitoring/` berisi `prometheus.yml` yang scrape aplikasi demo dan dirinya sendiri, `alert-rules.yml` dengan aturan down dan error, dan `compose.monitoring.yaml` untuk menjalankan Prometheus dan Grafana bersama aplikasi demo. Konfigurasi YAML di sini sudah divalidasi strukturnya oleh skrip repo ini. Menjalankan stack-nya masih untested karena Docker tidak ada di VM ini. Lihat `TESTED.md`.

## 7. Batas

- Grafana dan Loki memakai AGPL-3.0. Repo ini hanya menautkan dan mencontohkan konfigurasinya, tidak menyalin kodenya.
- Jangan kirim log produksi ke layanan pihak ketiga tanpa izin pemilik data.
- Alert yang tidak pernah dites sama dengan tidak ada alert.
