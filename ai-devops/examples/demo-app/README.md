# Aplikasi Demo

Aplikasi Node tanpa dependensi, dipakai untuk contoh Dockerfile, compose, health check, dan metrik Prometheus.

## Jalankan tanpa Docker

```bash
node server.js &
curl -s http://127.0.0.1:3000/health
curl -s http://127.0.0.1:3000/metrics
kill %1
```

Hasil yang benar: `/health` mengembalikan `{"status":"ok",...}` dengan status 200, dan `/metrics` mengembalikan teks Prometheus dengan baris `http_requests_total`.

## Jalankan dengan Docker

```bash
docker compose up --build
curl -s http://127.0.0.1:3000/health
```

Perintah Docker masih untested di VM ini karena Docker tidak ada di VM ini. Lihat `TESTED.md`.
