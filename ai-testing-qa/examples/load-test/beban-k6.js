// Skrip k6 contoh untuk endpoint /health server demo.
//
// Jalankan server demo dulu: python3 ../api-test/server.py
// Lalu: k6 run beban-k6.js
//
// Skenario: naik bertahap dari 1 ke 20 pengguna virtual selama
// 30 detik, tahan 1 menit, lalu turun. Batas yang dipakai:
// 95 persen request selesai di bawah 500 ms dan error di bawah 1 persen.
// Angka ini patokan awal, bukan janji SLA. Sesuaikan dengan target
// layananmu sendiri.
//
// Catatan: skrip ini belum dijalankan di VM ini karena k6 tidak
// terpasang di sana, lihat TESTED.md.

import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  stages: [
    { duration: "30s", target: 20 },
    { duration: "1m", target: 20 },
    { duration: "10s", target: 0 },
  ],
  thresholds: {
    http_req_duration: ["p(95)<500"],
    http_req_failed: ["rate<0.01"],
  },
};

export default function () {
  const res = http.get("http://127.0.0.1:8765/health");
  check(res, {
    "status 200": (r) => r.status === 200,
    "badan berisi ok": (r) => r.json("status") === "ok",
  });
  sleep(1);
}
