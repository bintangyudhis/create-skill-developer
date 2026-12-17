---
name: endpoint-auth-queue-design
description: "Rancang endpoint, auth, dan queue yang setara fungsinya dengan sistem referensi. Pakai saat spesifikasi endpoint dan skema database sudah ada dan pengguna minta dirancang implementasinya: handler, auth, validasi, dan pekerjaan latar. Hanya untuk sistem milik sendiri atau sistem contoh. Jangan pakai untuk meniru layanan nyata untuk menipu pengguna."
---

# Rancang Endpoint, Auth, dan Queue

## Batas etika

Skill ini merancang implementasi baru dari spesifikasi yang ditulis sendiri. Jangan meniru nama, branding, atau teks layanan referensi. Auth dirancang untuk pengguna sistem sendiri, bukan untuk mengambil alih akun orang lain. Lihat `SCOPE-AND-ETHICS.md` di repo ai-clone-backend.

## 1. Tulis handler per endpoint

Satu handler satu tanggung jawab: baca input, validasi, jalankan aturan bisnis, tulis respons. Urutan di dalam handler selalu sama:

1. Periksa auth bila endpoint butuh auth.
2. Validasi input dan kembalikan 400 bila tidak valid, dengan pesan field yang salah.
3. Periksa aturan bisnis dan kembalikan 422 bila aturan dilanggar.
4. Jalankan perubahan dalam satu transaksi bila ada lebih dari satu tulis.
5. Kembalikan status dan body sesuai spesifikasi.

Contoh dari server contoh repo ini, `POST /orders` di `examples/bookstore-api/server.py`:

- Token diperiksa dulu, tanpa token kembalikan 401.
- Body JSON dibaca, `book_id` dan `quantity` wajib ada, bila tidak ada kembalikan 400.
- Buku dicari, bila tidak ada kembalikan 404.
- Stok diperiksa, bila kurang kembalikan 422.
- Stok dikurangi dan order dibuat dalam satu transaksi SQLite, lalu kembalikan 201 dengan order.

Bila satu langkah gagal, langkah sesudahnya tidak jalan dan tidak ada tulis setengah jalan.

## 2. Rancang auth

Pilih model auth dari kebutuhan, bukan dari tren. Aturan dasar:

- Token disimpan sebagai hash di server, bukan teks biasa. Token yang dikirim ke klien hanya ditampilkan sekali saat dibuat.
- Token punya masa berlaku dan bisa dicabut. Endpoint pencabutan wajib ada.
- Kata sandi hanya disimpan sebagai hash dengan garam, tidak pernah sebagai teks biasa.
- Endpoint yang mengubah data selalu butuh auth. Endpoint baca boleh publik bila datanya memang publik.
- Rate limit dipasang di endpoint login dan pembuatan token.

Contoh di server contoh repo ini: token demo `demo-token-123` diterima di header `Authorization: Bearer demo-token-123`. Ini hanya untuk latihan lokal, bukan pola produksi. Di produksi, token dibuat acak per pengguna, disimpan sebagai hash, dan punya masa berlaku. Jangan meniru pola token demo ini di sistem nyata.

Framework referensi yang terverifikasi di `CURATION.md`:

- FastAPI (`fastapi/fastapi`, MIT, 105350 stars, commit `a11076c7e22a`): framework Python dengan validasi otomatis dari tipe dan dokumentasi OpenAPI yang dihasilkan dari kode.
- Express (`expressjs/express`, MIT, 69705 stars, commit `43fca52d28a4`): framework Node.js minimal untuk API REST.
- NestJS (`nestjs/nest`, MIT, 77189 stars, commit `f4ec6fd9ff38`): framework Node.js dengan modul, guard auth, dan queue yang terstruktur.

## 3. Rancang queue

Pekerjaan yang lambat atau bisa gagal dipindah ke queue, bukan dikerjakan di dalam request. Contoh yang layak masuk queue: kirim email, buat laporan, resize file, sinkronisasi ke layanan lain.

Tulis untuk tiap pekerjaan di queue:

- Nama pekerjaan dan pemicunya.
- Payload yang disimpan di queue, hanya ID dan data yang dibutuhkan, bukan objek besar.
- Jumlah percobaan ulang dan jeda antar percobaan.
- Apa yang terjadi bila semua percobaan gagal: ditulis ke dead letter queue dan dilaporkan, bukan dihapus diam diam.
- Apakah pekerjaan idempotent, yaitu aman dijalankan dua kali tanpa efek ganda. Bila tidak idempotent, tulis kunci idempotency yang dipakai.

Tool queue yang terverifikasi di `CURATION.md`:

- BullMQ (`taskforcesh/bullmq`, MIT, 9673 stars, commit `3dd4fa6c3234`): queue berbasis Redis untuk Node.js, dengan percobaan ulang, prioritas, dan pekerjaan terjadwal.

Contoh dari API toko buku: pengiriman email konfirmasi order masuk queue `send-order-email` dengan payload `order_id` saja. Pekerja mengambil order dari database berdasarkan ID, bukan dari payload, agar data yang dikirim selalu yang terbaru. Pekerjaan ini idempotent karena pengiriman dicatat di tabel dan tidak dikirim dua kali untuk order yang sama.

## 4. Tulis arsitektur

Tulis hasil rancangan ke `templates/architecture.md`: lapisan, alur request, tempat auth diperiksa, tempat queue dipakai, dan batas tiap lapisan. Bila rancangan berubah, ubah berkas ini dulu, baru ubah kode.

## 5. Validasi input

Validasi dilakukan di dua tempat: skema request dan aturan bisnis. Pustaka validasi yang terverifikasi di `CURATION.md`:

- Ajv (`ajv-validator/ajv`, MIT, 14902 stars, commit `f177fe323420`): validasi JSON Schema di JavaScript.
- jsonschema (`python-jsonschema/jsonschema`, MIT, 5011 stars, commit `c17aa6602358`): validasi JSON Schema di Python. Dipakai di tes kontrak repo ini dan teruji jalan.

## Contoh input ke output nyata

Input: spesifikasi endpoint dan skema database API toko buku contoh di repo ini.

Output: server contoh `examples/bookstore-api/server.py` yang mengimplementasikan 6 endpoint dengan auth token, validasi, transaksi stok, dan status code sesuai spesifikasi. Tes kontrak membuktikan 14 tes lolos, 0 gagal, termasuk 401 tanpa token, 404 untuk buku yang tidak ada, dan 422 untuk stok kurang. Queue email hanya dirancang di dokumen, belum diimplementasikan di server contoh, dan ditulis sebagai untested di `TESTED.md`.

## Yang tidak boleh dilakukan skill ini

- Menulis handler yang mengubah data tanpa transaksi saat ada lebih dari satu tulis.
- Menyimpan token atau kata sandi sebagai teks biasa.
- Mengerjakan pekerjaan lambat di dalam request tanpa alasan tertulis.
- Menghapus pekerjaan gagal dari queue tanpa jejak.
- Mengaku auth aman bila token masih hardcode seperti token demo di contoh.
