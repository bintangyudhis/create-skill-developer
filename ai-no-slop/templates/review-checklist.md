# Checklist Review Output AI

Pakai checklist ini untuk memeriksa output AI apa pun sebelum dikirim: teks, desain, kode, atau riset. Isi kolom temuan dengan kutipan persis dan lokasi barisnya. Output lolos hanya bila semua baris di bagian A terjawab ya dan semua temuan di bagian B sudah diperbaiki atau dicatat sebagai pengecualian dengan alasan.

## A. Aturan tulisan (berlaku untuk semua output)

- [ ] Tidak ada karakter em dash (U+2014) dan tidak ada karakter en dash (U+2013).
- [ ] Titik koma seminimal mungkin.
- [ ] Tidak ada emoji, kecuali pengguna memintanya secara eksplisit.
- [ ] Tidak ada kata dari daftar ini: unlock, elevate, empower, delve, showcase, testament, landscape, journey, robust, game-changer, next-level, seamless, cutting-edge, revolutionary, luar biasa, sangat menarik, dengan bangga, tentunya, era baru, terobosan.
- [ ] Tidak ada pembuka yang mengumumkan isi ("Mari kita bahas", "Pada artikel ini") dan tidak ada penutup artefak chat ("Semoga membantu", "Beri tahu saya bila ada pertanyaan").
- [ ] Tidak ada klaim besar tanpa bukti ("terbaik", "revolusioner", "dipercaya ribuan") tanpa nama, angka, atau sumber yang bisa dicek.
- [ ] Tidak ada daftar bullet atau bernomor yang isinya sebenarnya satu atau dua kalimat biasa.
- [ ] Tidak ada kalimat pasif tanpa pelaku dan tidak ada atribusi kabur ("para ahli berkata").
- [ ] Penutup memberi langkah berikut atau keputusan, bukan ringkasan ulang.

## B. Teks

- [ ] Setiap angka dan klaim punya sumber yang bisa dicek, atau klaimnya sudah dipotong.
- [ ] Kalimat pendek, aktif, dan menyebut pelakunya.
- [ ] Suara penulis dipertahankan, teks tidak disterilkan sampai hambar.

## C. Desain

- [ ] Arah estetika tertulis dalam satu baris: jenis halaman, audiens, bahasa visual, dial ENERGY, RHYTHM, MOTION.
- [ ] Palet aktif maksimal 2 sampai 3 warna inti plus 1 aksen.
- [ ] Tidak ada gradient ungu generik, glassmorphism di semua permukaan, glow di mana-mana, dan grid latar tanpa alasan.
- [ ] Struktur mengikuti kebutuhan konten, bukan template. Tidak ada bagian testimoni, statistik, atau FAQ bila datanya tidak nyata.
- [ ] Setiap tombol dan tautan berfungsi dan mengarah ke tujuan yang ada.
- [ ] Tiga state tampil untuk setiap tampilan data: kosong, loading, error.
- [ ] Kontras teks memenuhi WCAG AA, keyboard bisa dipakai penuh, target ketuk minimal 44px.
- [ ] Layout mobile dicek: tidak ada overflow horizontal, teks tidak keluar dari wadah.

## D. Kode

- [ ] Build lolos dan tes yang ada sudah dijalankan, hasilnya dicatat.
- [ ] Setiap nama fungsi, endpoint, kolom, dan opsi konfigurasi dicek dari kode sumber atau dokumentasi resmi.
- [ ] Tidak ada dependensi fiktif dan tidak ada import dari paket yang tidak tercatat di manifest.
- [ ] Komentar hanya menjelaskan alasan, batasan, atau perilaku yang tidak jelas.
- [ ] Tidak ada banner dekoratif, narasi langkah, label kosong, TODO kabur, dan komentar yang mengulang kode.
- [ ] Jalur gagal ditangani secara eksplisit dan input divalidasi di batas sistem.
- [ ] Kode mati dan import yang tidak terpakai sudah dihapus.
- [ ] Tidak ada secret, token, atau kredensial di diff.

## E. Riset

- [ ] Setiap sumber dicek langsung lewat API atau halaman aslinya.
- [ ] Setiap sumber lolos syarat keras: ada, tidak archived, lisensi jelas, update kurang dari 12 bulan.
- [ ] Setiap klaim dan angka punya sumber dan tanggal cek.
- [ ] Tidak ada URL yang ditulis tanpa dibuka.
- [ ] Sumber yang gagal verifikasi dibuang dan dicatat beserta alasannya.
- [ ] Yang belum diuji diberi label `untested` beserta alasannya.

## Catatan temuan

| No | Lokasi | Temuan | Perbaikan |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

## Hasil

- Jumlah temuan:
- Lolos: ya / tidak
- Pengecualian dengan alasan:
- Diperiksa oleh:
- Tanggal:
