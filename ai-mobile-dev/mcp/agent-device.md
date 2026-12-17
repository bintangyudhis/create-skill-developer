# MCP agent-device

Server MCP dan CLI dari `callstack/agent-device`. Lisensi MIT. Repo terverifikasi: 5.705 stars, push terakhir 2026-12-12, tidak archived.

Sumber: https://github.com/callstack/agent-device
Dokumentasi: https://agent-device.dev/docs/installation

## Fungsi

Lapisan perangkat open source untuk agen AI. Agen mengendalikan aplikasi di emulator Android, simulator iOS, perangkat fisik, TV, web, dan desktop lewat CLI, MCP server, atau API Node.js. Agen membaca snapshot aksesibilitas yang hemat token, bukan hanya screenshot.

## Pasang

Butuh Node.js 22.12 atau lebih baru. Web automation butuh Node.js 24 atau lebih baru.

```bash
npm install -g agent-device@nightly-0.22
agent-device doctor
agent-device help workflow
```

Paket npm `agent-device` versi stabil 0.22.2 saat dicek 2026-12-12. Perintah di atas mengikuti README resmi repo.

Jalankan `doctor` sendiri sebelum menyerahkan CLI ke agen. Perintah itu memeriksa target yang tersedia di mesinmu.

## Perintah yang bisa dilakukan agen

- Memeriksa layar lewat snapshot aksesibilitas
- Mengendalikan aplikasi di emulator, simulator, dan perangkat fisik
- Debug, replay, dan profiling alur aplikasi
- Menyimpan bukti hasil aksi untuk review

## Batas

- Mendukung banyak platform, jadi konfigurasinya lebih berat dari MCP khusus Android.
- Butuh emulator atau perangkat nyata. Tidak jalan di VM ini tanpa itu.
- Versi nightly bisa berubah cepat. Pin versi yang sudah dites bila dipakai di tim.
