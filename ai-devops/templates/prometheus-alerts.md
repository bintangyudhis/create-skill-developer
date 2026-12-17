# Template Prometheus dan Alert

Konfigurasi di bawah dipakai bersama aplikasi demo di repo ini. Salin ke stack monitoring-mu dan sesuaikan nama job dan alamat target.

## prometheus.yml

```yaml
global:
  scrape_interval: 15s
scrape_configs:
  - job_name: demo-app
    static_configs:
      - targets: ["app:3000"]
  - job_name: prometheus
    static_configs:
      - targets: ["localhost:9090"]
rule_files:
  - alert-rules.yml
alerting:
  alertmanagers:
    - static_configs:
        - targets: ["alertmanager:9093"]
```

## alert-rules.yml

```yaml
groups:
  - name: demo-app
    rules:
      - alert: ServiceDown
        expr: up{job="demo-app"} == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "Layanan demo-app down"
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) / rate(http_requests_total[5m]) > 0.05
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Error 5xx di atas 5 persen selama 5 menit"
      - alert: DiskAlmostFull
        expr: (node_filesystem_avail_bytes / node_filesystem_size_bytes) < 0.15
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Disk tersisa kurang dari 15 persen"
```

Catatan: aturan `HighErrorRate` dan `DiskAlmostFull` butuh metrik `http_requests_total` dan node exporter. Bila metrik itu belum ada, aturan itu tidak berbunyi. Jangan anggap alert jalan sebelum dites dengan mematikan layanan contoh di staging.

## Dashboard Grafana

Panel minimal yang wajib ada:

1. Request per detik per service.
2. Latensi p95 per endpoint.
3. Persen error 5xx.
4. CPU, memori, dan disk per host.

Satu dashboard satu layanan. Jangan campur banyak layanan dalam satu dashboard sampai empat panel di atas ada.

## Status tes

Berkas YAML di `examples/monitoring/` sudah divalidasi strukturnya oleh skrip repo ini. Menjalankan Prometheus dan Grafana masih untested karena Docker tidak ada di VM ini. Lihat `TESTED.md`.
