---
name: otomasi-tugas-harian
description: "Mengotomasi tugas harian yang berulang: email, berkas, jadwal, dan notifikasi, dengan mode kering dulu dan log tiap aksi. Pakai saat pengguna minta tugas rutinnya jalan sendiri tanpa pengawasan, mulai dari merapikan berkas sampai pengingat berkala."
---

# Otomasi Tugas Harian

Sumber: `apache/airflow` (Apache-2.0, commit `16451559f944`), `PrefectHQ/prefect` (Apache-2.0, commit `d205e38bcb06`), `dagster-io/dagster` (Apache-2.0, commit `d30dd5014e18`), `triggerdotdev/trigger.dev` (Apache-2.0, commit `13adb6cf6fbe`), `temporalio/sdk-python` (MIT, commit `4cfe7c3f7700`), `ansible/ansible` (GPL-3.0, commit `22fb71e03799`), `rundeck/rundeck` (Apache-2.0, commit `b0b49086b8a4`). Detail skor ada di `CURATION.md`. Ansible hanya ditautkan tanpa salin kode karena lisensinya GPL-3.0.

## 1. Pilih tugas yang memang berulang dan membosankan

Tugas yang layak diotomasi punya tiga ciri: terjadi minimal sekali seminggu, langkahnya sama tiap kali, dan hasilnya bisa diperiksa. Merapikan unduhan, mengirim ringkasan harian, dan mengingatkan deadline adalah contoh yang layak. Tugas yang langkahnya berubah tiap kali belum layak diotomasi, tuliskan dulu langkahnya sampai stabil.

## 2. Mode kering dulu, aksi nyata belakangan

Setiap otomasi baru dijalankan dulu dalam mode kering: ia mencetak apa yang akan dilakukan tanpa mengubah apa pun. Baru setelah daftar aksi itu diperiksa manusia, mode nyata diaktifkan. Aturan ini mencegah otomasi menghapus atau memindahkan berkas yang salah pada hari pertama. Contoh nyata di repo ini, `examples/otomasi-harian/rapikan.py`: mode kering mencetak rencana pemindahan berkas, mode nyata baru memindahkan setelah pengguna menambahkan flag `--jalankan`. Hasil tesnya ada di `TESTED.md`.

## 3. Log tiap aksi dengan waktu dan hasil

Tiap aksi mencatat waktu, apa yang dilakukan, dan berhasil atau gagal. Log adalah satu satunya cara mengetahui otomasi yang berjalan diam diam itu masih bekerja atau sudah gagal seminggu. Simpan log ke berkas, bukan hanya ke layar, dan periksa log itu minimal seminggu sekali pada bulan pertama.

## 4. Email, jadwal, dan notifikasi

- Email: kirim lewat layanan email resmi dengan kredensial dari environment variable, bukan dari kode. Jangan pernah menulis kata sandi email di skrip. Untuk latihan, cukup tulis draf email ke berkas, jangan kirim sungguhan.
- Jadwal: tugas harian cukup memakai cron di sistem atau jadwal bawaan layanan seperti Airflow dan Prefect. Jangan membuat penjadwal sendiri bila cron sudah cukup.
- Notifikasi: satu notifikasi per kejadian penting, bukan per langkah. Notifikasi yang terlalu sering akan diabaikan, dan otomasi yang gagal jadi tidak ketahuan.

## 5. Pilih alat sesuai skala

- Satu skrip di satu mesin: cron ditambah skrip Python seperti contoh di repo ini. Cukup untuk tugas pribadi.
- Tugas terjadwal dengan retry dan pantauan: Prefect atau Trigger.dev, ringan dan mudah dibaca.
- Banyak tugas dengan dependensi antar tugas: Airflow atau Dagster, punya grafik dependensi dan riwayat eksekusi.
- Tugas yang harus tahan gagal di tengah jalan dan bisa dilanjutkan: Temporal, menyimpan state tiap langkah.
- Tugas di banyak server: Ansible atau Rundeck, menjalankan perintah yang sama di banyak mesin.

## 6. Batas alat

Airflow, Prefect, Dagster, Trigger.dev, Temporal, Ansible, dan Rundeck masih `untested` di VM ini karena butuh server, Docker, atau pemasangan dependensi. Yang teruji jalan adalah skrip pustaka standar di `examples/otomasi-harian/rapikan.py` dan templat jadwal di `examples/otomasi-harian/jadwal-harian.md`.
