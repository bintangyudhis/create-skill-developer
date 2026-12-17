---
name: workflow-n8n
description: "Membangun workflow n8n dari trigger sampai aksi, dengan kredensial aman, error handling, dan pengujian sebelum diaktifkan. Pakai saat pengguna minta otomasi antar layanan, webhook, jadwal, atau memindahkan data antar aplikasi tanpa menulis server sendiri."
---

# Workflow n8n

Sumber: `n8n-io/n8n` (Sustainable Use License, commit `306b2f2e34db`), `czlonkowski/n8n-mcp` (MIT, commit `e3e70ba11af4`), `activepieces/activepieces` (lisensi campuran, commit `08639fbf140b`), `windmill-labs/windmill` (Apache-2.0 dan AGPL-3.0, commit `77575c878ba5`). Detail skor ada di `CURATION.md`. n8n bukan MIT atau Apache. Repo ini hanya menautkannya tanpa menyalin kode.

## 1. Tulis tujuannya dalam satu kalimat

Satu workflow mengerjakan satu tugas. Contoh: "Setiap ada order baru di form, kirim ringkasannya ke channel chat tim dan simpan barisnya ke spreadsheet." Bila kalimat tujuannya memakai kata dan lebih dari dua kali, pecah menjadi dua workflow. Workflow yang mengerjakan terlalu banyak hal sulit dites dan sulit diperbaiki saat satu layanan mati.

## 2. Pilih trigger yang tepat

- Webhook: dipakai saat layanan lain mengirim event, misalnya form terkirim atau pembayaran berhasil. Webhook n8n memberi URL sendiri. Simpan URL itu sebagai secret, bukan di chat publik.
- Jadwal: dipakai untuk tugas berkala, misalnya ringkasan harian jam 07.00. Jangan pakai jadwal tiap menit untuk tugas yang cukup sekali sehari.
- Manual: dipakai saat menguji. Setiap workflow baru diuji manual dulu sebelum trigger aslinya diaktifkan.

Contoh nyata di repo ini, `examples/workflow-n8n/workflow-contoh.json`: trigger manual, lalu node HTTP Request mengambil satu post dari API publik JSONPlaceholder, lalu node Set menyusun ringkasan. Berkas itu JSON n8n yang valid dan diperiksa di `TESTED.md`.

## 3. Satu node, satu perubahan data

Tiap node mengubah data satu kali dan namanya menjelaskan perubahan itu, misalnya `Ambil Order Baru`, bukan `Node 3`. Data antar node mengalir sebagai item JSON. Sebelum node berikutnya, buka output node sebelumnya dan pastikan field yang dibutuhkan memang ada. Kesalahan paling umum di n8n adalah node yang membaca field yang tidak ada karena nama field berubah di node sebelumnya.

## 4. Kredensial aman

Kredensial disimpan di fitur Credentials n8n, tidak pernah ditulis di dalam node, di nama workflow, atau di berkas JSON yang dibagikan. Token dan API key yang bocor di JSON workflow yang dibagikan adalah kebocoran nyata, bukan sekadar contoh buruk. Untuk layanan yang mendukung, pakai OAuth, bukan API key mentah. Bila workflow harus dibagikan, ekspor dulu lalu hapus semua kredensial dari hasil ekspor.

## 5. Error handling di tiap jalur yang bisa gagal

Setiap node HTTP Request dan node layanan luar diberi jalur error: node IF untuk memeriksa status, atau pengaturan error workflow di n8n untuk mengirim notifikasi saat workflow gagal. Aturan minimum:

- Bila layanan luar mengembalikan 429 atau 5xx, jangan langsung gagal. Tunggu lalu coba lagi dengan jeda yang membesar, lihat skill integrasi-api.
- Bila data masuk tidak lengkap, hentikan di node IF dan catat alasannya, jangan teruskan data setengah jadi ke layanan berikutnya.
- Setiap kegagalan mengirim satu notifikasi ke pemilik workflow, bukan ke seluruh tim.

## 6. Uji sebelum aktif, lalu pantau

Uji dengan data nyata tapi kecil: satu event, bukan seratus. Periksa output tiap node, bukan hanya node terakhir. Setelah aktif, periksa riwayat eksekusi n8n pada hari pertama dan pada minggu pertama. Workflow yang tidak pernah dicek riwayatnya akan diam diam gagal selama berminggu minggu.

## 7. Batas alat

n8n self-host butuh server yang jalan terus. n8n Cloud berbayar setelah jatah gratis habis. MCP n8n dari `czlonkowski/n8n-mcp` masih `untested` di VM ini karena butuh n8n yang jalan dan token API. Activepieces dan Windmill adalah alternatif open source yang dicatat di `CURATION.md`, keduanya hanya ditautkan tanpa contoh yang dijalankan di VM ini.
