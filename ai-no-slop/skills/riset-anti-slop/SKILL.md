---
name: riset-anti-slop
description: "Lakukan riset yang bisa dicek ulang: tanpa fakta atau URL karangan, setiap klaim ada sumbernya. Pakai saat mencari repo, tool, pustaka, atau referensi untuk proyek apa pun, dan saat memeriksa klaim di teks hasil AI. Verifikasi langsung ke sumbernya sebelum menulis apa pun."
---

# Riset Anti Slop

Riset yang bagus bisa dicek ulang oleh orang lain dalam lima menit. Setiap klaim menyebut sumbernya, setiap URL sudah dibuka, dan setiap angka punya tanggal cek. Riset yang buruk terlihat meyakinkan dan runtuh begitu satu tautan diklik.

Aturan pertama: jangan pernah menulis nama repo, tool, URL, angka, atau tanggal dari ingatan tanpa cek. Ingatan model tentang dunia luar sudah basi pada hari ia ditulis.

## Cara pakai

1. Tulis dulu pertanyaan riset dalam satu kalimat. Contoh: "Cari pustaka Python untuk transkripsi ucapan ke teks yang masih aktif."
2. Cari kandidat dari sumber yang bisa dicek: API GitHub, halaman repo, dokumentasi resmi, atau situs resmi proyek.
3. Verifikasi tiap kandidat dengan checklist di bawah. Kandidat yang gagal satu syarat keras dibuang, bukan dipertahankan.
4. Catat hasil verifikasi di tabel kurasi: nama, stars, lisensi, aktivitas commit, commit terpin, dan hasil baca kode. Bila ada yang tidak bisa dicek, tulis `untested` dan alasannya.

## Syarat keras

Kandidat lolos hanya bila semua syarat ini terpenuhi:

- Repo atau halaman ada dan URL valid, dicek langsung lewat API atau halaman itu sendiri.
- Tidak archived.
- Ada lisensi yang jelas. MIT, Apache-2.0, dan BSD diutamakan. Lisensi `NOASSERTION` di API berarti lisensi tidak tercatat, cek berkas lisensi di repo sebelum memakai. Bila tidak ada lisensi sama sekali, buang.
- Update terakhir kurang dari 12 bulan, dihitung dari tanggal cek.
- Bila kandidat adalah kode yang akan dipakai, baca struktur repo dan README-nya. Catat bila ada kode yang mencurigakan.

## Pola 1: Fakta karangan

- **Pola:** angka, tanggal, nama, atau kutipan yang ditulis seolah fakta padahal tidak dicek. Model mengisi kekosongan dengan hal yang terdengar masuk akal.
- **Alasan:** fakta karangan adalah jenis slop yang paling merusak, karena pembaca tidak bisa membedakannya dari fakta nyata tanpa mengecek sendiri.
- **Buruk:**
  > Pustaka ini dipakai 2 juta pengembang dan terakhir diperbarui minggu lalu.
  Kalimat itu ditulis tanpa membuka halaman repo.
- **Baik:**
  > Pustaka ini punya 27.457 stars di GitHub dan push terakhir 25 Nov 2026, dicek 13 Des 2026 lewat API GitHub.

## Pola 2: URL karangan

- **Pola:** tautan yang terlihat valid tapi tidak pernah dibuka: nama domain yang ditebak, path yang dikarang, atau tautan ke halaman yang tidak ada.
- **Alasan:** URL yang ditebak hampir selalu salah, dan pembaca yang mengkliknya menemukan halaman 404 atau halaman yang salah.
- **Buruk:**
  > Dokumentasi lengkap ada di https://docs.contoh-tool.dev/panduan (tautan ini tidak pernah dibuka).
- **Baik:**
  > Dokumentasi ada di https://ffmpeg.org/documentation.html, dibuka 13 Des 2026, halaman memuat daftar lengkap filter dan contoh perintah.

## Pola 3: Klaim tanpa sumber

- **Pola:** kalimat yang menyatakan fakta tanpa menyebut dari mana fakta itu berasal: "Penelitian menunjukkan", "Sudah terbukti", "Banyak orang memakai".
- **Alasan:** klaim tanpa sumber tidak bisa dicek ulang. Bila sumbernya nyata, menyebutnya hanya butuh satu baris.
- **Buruk:**
  > Penelitian menunjukkan pendekatan ini 3 kali lebih cepat.
- **Baik:**
  > Benchmark di README repo mencatat pendekatan ini 3,1 kali lebih cepat dari baseline pada 100 berkas uji, diukur 8 Des 2026. Tautan ke benchmark ada di CURATION.md.

## Pola 4: Satu sumber untuk semua klaim

- **Pola:** seluruh riset bersandar pada satu halaman, satu blog, atau satu jawaban model lain, tanpa sumber kedua.
- **Alasan:** satu sumber bisa salah, basi, atau bias. Klaim penting butuh konfirmasi kedua dari sumber yang independen.
- **Buruk:** daftar 10 tool yang semuanya diambil dari satu artikel blog 2023 tanpa cek satu pun repo aslinya.
- **Baik:** tiap tool dicek ke repo aslinya lewat API GitHub, dan angka stars serta tanggal push dicatat dengan tanggal cek.

## Cara memverifikasi klaim

Pakai langkah ini sesuai jenis klaim:

1. **Repo GitHub ada dan aktif:** panggil `GET https://api.github.com/repos/{owner}/{repo}`. Catat `stargazers_count`, `license.spdx_id`, `archived`, dan `pushed_at`. Lalu panggil `GET /repos/{owner}/{repo}/commits?per_page=1` untuk commit terpin.
2. **Lisensi tidak tercatat di API:** buka daftar berkas repo dan cari berkas `LICENSE`, `COPYING`, atau `LICENSE.md`. Baca isinya sebelum memakai.
3. **Klaim angka di dokumentasi:** buka halaman dokumentasi itu sendiri dan cari angka yang sama. Bila angka hanya ada di teks hasil AI, anggap karangan sampai terbukti.
4. **Klaim "terbaru" atau "masih aktif":** bandingkan tanggal push terakhir dengan tanggal hari ini. Lebih dari 12 bulan berarti tidak aktif.
5. **Kode mencurigakan:** baca daftar berkas dan README. Cari skrip yang mengunduh dan menjalankan kode dari jaringan, kredensial yang tertulis di kode, dan instruksi yang meminta akses di luar keperluan tool. Bila menemukan, buang kandidat dan catat alasannya.

## Yang tidak boleh dilakukan

- Jangan mengutip halaman yang tidak dibuka.
- Jangan menulis tanggal cek yang bukan tanggal cek yang sebenarnya.
- Jangan memakai lisensi AGPL untuk kode yang akan dipakai sebagai layanan jaringan tanpa memahami konsekuensinya dan tanpa persetujuan pemilik proyek.
- Jangan menyalin kode tanpa atribusi dan tanpa mempertahankan lisensi aslinya.

## Checklist

Jalankan ini sebelum riset dinyatakan selesai. Semua jawaban harus ya:

- [ ] Pertanyaan riset tertulis dalam satu kalimat.
- [ ] Setiap kandidat dicek langsung lewat API atau halaman aslinya, bukan dari ingatan.
- [ ] Setiap kandidat lolos semua syarat keras: ada, tidak archived, lisensi jelas, update kurang dari 12 bulan.
- [ ] Setiap klaim dan angka di hasil riset punya sumber dan tanggal cek.
- [ ] Tidak ada URL yang ditulis tanpa dibuka.
- [ ] Kandidat yang gagal verifikasi dibuang dan dicatat di tabel sumber yang dibuang beserta alasannya.
- [ ] Tabel kurasi berisi stars, lisensi, aktivitas commit, commit terpin, dan hasil baca kode untuk tiap sumber.
- [ ] Yang belum diuji diberi label `untested` beserta alasannya, bukan ditulis seolah sudah dites.
