---
name: load-test
description: "Merancang uji beban dengan k6 atau Locust: skenario naik bertahap, metrik yang dibaca, dan cara menentukan batas lolos dari data nyata. Pakai saat pengguna minta uji beban endpoint, penentuan kapasitas, atau penjelasan arti p95, throughput, dan error rate."
---

# Load Test

Sumber: `grafana/k6` (AGPL-3.0, commit `094443d6e3d3`), `locustio/locust` (MIT, commit `ecaf8a3b39ff`). Detail skor ada di `CURATION.md`.

## 1. Tentukan dulu pertanyaan yang dijawab

Uji beban yang baik berangkat dari satu pertanyaan, contohnya: berapa pengguna bersamaan yang masih dilayani endpoint login di bawah 500 ms sebelum error naik di atas 1 persen. Tanpa pertanyaan, hasil tes hanya angka yang tidak bisa diputuskan lolos atau gagal. Tulis pertanyaannya sebelum menulis skrip.

## 2. Skenario naik bertahap, bukan langsung penuh

Beban langsung penuh menyembunyikan titik patah dan membuat hasil sulit dibaca. Pola yang dipakai di `examples/load-test/beban-k6.js`: naik dari 1 ke 20 pengguna virtual selama 30 detik, tahan 1 menit, lalu turun 10 detik. Titik patah terlihat dari grafik latensi dan error yang mulai naik pada tahap tertentu.

```js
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
```

## 3. Metrik yang dibaca dan artinya

- Latensi p95: 95 persen request selesai di bawah angka ini. Lebih jujur daripada rata-rata, karena rata-rata disembunyikan oleh request cepat yang banyak.
- Latensi p99: ekor paling lambat, penting untuk layanan yang janjinya ke semua pengguna, bukan ke sebagian besar.
- Throughput: request per detik yang dilayani. Bila throughput berhenti naik walau pengguna virtual ditambah, sistem sudah jenuh.
- Error rate: persen request gagal. Naiknya error rate bersamaan dengan naiknya latensi menandai titik patah.
- Jangan menilai dari satu angka saja. Sistem yang p95-nya bagus tapi error rate 5 persen tetap gagal.

## 4. Batas lolos ditentukan dari kebutuhan, bukan dari hasil tes

Batas seperti p95 di bawah 500 ms dan error di bawah 1 persen ditulis sebelum tes jalan, seperti `thresholds` di contoh k6. Bila batas ditulis setelah melihat hasil, tes tidak lagi menguji apa pun. Bila hasil gagal melewati batas, yang diperbaiki adalah sistem atau batasnya yang didiskusikan ulang dengan alasan, bukan skrip tesnya.

## 5. Uji beban ringan yang benar-benar dijalankan di repo ini

Repo ini memakai skrip Python tanpa dependensi luar di `examples/load-test/beban.py`, yang menembak endpoint `/health` server demo dari 10 utas sekaligus. Hasil nyata pada 13 Des 2026:

| Ukuran | Nilai |
|---|---|
| Total request | 100 |
| Sukses (200) | 100 |
| Gagal | 0 |
| Request per detik | 156.2 |
| Latensi median | 5.3 ms |
| Latensi p95 | 541.9 ms |
| Latensi maks | 614.7 ms |

Catatan jujur: p95 541.9 ms jauh di atas median 5.3 ms karena request pertama menanggung biaya awal server demo. Itu pemanasan, bukan kapasitas server. Pada uji beban sungguhan, abaikan menit pertama atau jalankan pemanasan dulu sebelum mengukur. Skrip k6 di repo ini belum dijalankan karena k6 tidak terpasang di VM ini, lihat `TESTED.md`.

## 6. k6 lawan Locust

k6 memakai skrip JavaScript, ringan, dan cocok untuk pipeline CI karena hasil dan batas lolosnya bisa ditulis sebagai kode. Locust memakai Python, punya antarmuka web untuk memantau tes yang sedang jalan, dan cocok untuk tim Python yang butuh skenario kompleks. Keduanya hanya menembak layanan yang kamu miliki atau yang mengizinkan. Jangan menembak layanan orang lain tanpa izin.

## 7. Menjalankan tes

Jalankan server demo dulu:

```bash
python3 examples/api-test/server.py
```

Lalu dari terminal lain:

```bash
python3 examples/load-test/beban.py
```

Untuk k6, setelah k6 terpasang:

```bash
k6 run examples/load-test/beban-k6.js
```

## 8. Tanda load test yang buruk

- Beban langsung penuh tanpa tahap naik.
- Hanya rata-rata latensi yang dilaporkan, tanpa p95 dan error rate.
- Batas lolos ditulis setelah hasil keluar.
- Tes menembak layanan produksi atau layanan orang lain.
- Data tes memakai akun dan data produksi sungguhan.
- Hasil satu kali jalan langsung disimpulkan tanpa diulang untuk memastikan angkanya stabil.
