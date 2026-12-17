---
name: video-affiliate
description: Alur membuat video affiliate bentuk pendek untuk TikTok dan Reels. Hook dua detik pertama, struktur demo produk dari masalah ke demo ke bukti ke harga ke CTA, variasi template untuk uji A/B, caption dan hashtag, serta aturan kejujuran yang melarang klaim palsu. Pakai setiap kali membuat video affiliate atau video promosi produk. Wajib lolos gerbang kualitas video sebelum dikirim.
---

# Video Affiliate

Skill ini diadaptasi dari skill lokal Yudhis `video-affiliate`, ditulis sendiri untuk Muse. Tujuannya video affiliate yang menjual karena demonya jelas, bukan karena klaimnya dilebihkan.

## 1. Hook dua detik pertama

Penonton memutuskan lanjut atau lewati dalam dua detik pertama. Aturannya:

- Produk terlihat di frame pertama, sedang dipakai atau dipegang, bukan masih di dalam kemasan di atas meja.
- Satu kalimat hook yang menyebut masalah atau hasil konkret, ditampilkan sebagai teks besar sekaligus diucapkan bila ada suara. Contoh pola: "Meja sempit? Lampu ini lipatnya segini." Hindari pola kosong seperti "Kalian harus tahu produk ini" atau "Viral banget".
- Gerakan di detik pertama: produk dibuka, dilipat, dinyalakan, atau dituang. Frame pertama yang diam adalah hook yang gagal.
- Jangan mulai dengan logo, salam pembuka, atau nama toko. Semua itu pindah ke akhir atau dihapus.

## 2. Struktur demo produk

Satu video satu produk, urutan tetap:

1. Masalah, 0 sampai 3 detik: tunjukkan keadaan sebelum, sejelas mungkin secara visual.
2. Demo, 3 sampai 15 detik: produk dipakai sungguhan dari awal sampai hasil terlihat. Potong bagian menunggu, pertahankan bagian yang membuktikan cara kerja.
3. Bukti, 15 sampai 22 detik: hasil akhir dari dekat, perbandingan sebelum dan sesudah, atau angka yang bisa diukur, waktu atau berat atau ukuran, bila memang terukur.
4. Harga, 22 sampai 26 detik: harga nyata dari halaman produk, disebut apa adanya termasuk ongkir atau syaratnya bila relevan.
5. CTA, 3 detik terakhir: satu ajakan tunggal, misalnya "Klik keranjang kuning, stok dan harga sesuai yang tampil di sana." Jangan dua ajakan berbeda dalam satu video.

Total durasi 20 sampai 35 detik untuk demo tunggal. Lebih panjang hanya bila demo memang punya banyak tahap yang semuanya perlu terlihat.

Teknik potong, reframe, teks, dan ekspor mengikuti skill `klip-gameplay` dan `render-ekspor`. Teks harga dan nama produk diisi dari data produk nyata tiap render, bukan ditulis permanen di template.

## 3. Variasi template untuk uji A/B

- Buat minimal dua varian per produk, dan ubah hanya satu variabel per pasangan uji: hook, bidikan pertama, atau CTA. Mengubah semuanya sekaligus membuat hasil uji tidak bisa dibaca.
- Simpan template sebagai resep tertulis: urutan bidikan, teks di layar, titik potong, musik. Varian baru dibuat dari resep yang sama, bukan dari nol.
- Catat hasil tiap varian, tayangan, rasio tonton tuntas, dan klik keranjang, di catatan proyek supaya keputusan berikutnya berbasis angka, bukan perasaan.

## 4. Caption dan hashtag

- Caption satu sampai dua kalimat: kalimat pertama mengulang manfaat utama dengan kata yang dicari pembeli, kalimat kedua berisi CTA yang sama dengan video.
- Hashtag 3 sampai 5: satu kategori produk, satu masalah atau kegunaan, satu nama produk atau merek, sisanya kata pencarian umum yang relevan. Daftar hashtag yang sama persis di semua video terlihat seperti spam dan tidak membantu pencarian.
- Sematkan komentar pertama berisi tautan produk dan satu fakta yang tidak muat di video, misalnya varian warna atau garansi resmi, hanya bila faktanya benar.
- Tulis di deskripsi bahwa tautan adalah tautan affiliate bila memang begitu. Kejujuran soal ini melindungi akun dan tidak menurunkan penjualan secara berarti.

## 5. Aturan kejujuran, tidak bisa ditawar

- Dilarang klaim diskon, harga coret, atau promo yang tidak ada di halaman produk saat video dibuat. Harga selalu dari sumber nyata: halaman produk, katalog penjual, atau tautan affiliate itu sendiri.
- Dilarang testimoni karangan, tangkapan layar ulasan palsu, dan angka hasil karangan, misalnya "terjual 10 ribu" tanpa data.
- Dilarang menjanjikan hasil yang tidak bisa dibuktikan demonya, seperti memutihkan, menyembuhkan, atau melipatgandakan uang.
- Produk yang belum pernah dicoba tidak boleh dibicarakan seolah sudah dicoba. Bila video hanya berbasis materi penjual, katakan "menurut halaman produknya" dan batasi klaim pada isi halaman itu.
- Bila fakta produk berubah, harga naik atau stok habis, video lama disunting keterangannya atau diturunkan, bukan dibiarkan menyesatkan.

## 6. Produksi dan gerbang terakhir

Produksi mengikuti alat yang tersedia: edit klip nyata dengan FFmpeg, lihat skill `klip-gameplay`, atau template Remotion untuk produk dengan data terstruktur, lihat skill `motion-graphics-remotion`. Sebelum berkas apa pun dikirim, jalankan skill `gerbang-kualitas-video` dan laporkan checklistnya apa adanya.
