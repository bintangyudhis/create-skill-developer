---
name: hook-judul
description: Tulis hook 3 detik pertama dan judul klip yang jujur dari isi momen itu sendiri, tanpa clickbait palsu, tanpa angka karangan, dan tanpa janji yang tidak ada di video. Pakai saat pengguna minta hook, judul, caption, atau teks pembuka untuk klip pendek.
---

# Hook dan Judul yang Jujur

Penonton memutuskan lanjut atau lewati dalam 3 detik pertama. Hook yang kuat datang dari momen itu sendiri, bukan dari kalimat baru yang mengada-ada. Aturan kejujuran di skill ini diadaptasi dari skill video-affiliate milik Yudhis (bintangyudhis) dan tidak bisa ditawar.

## 1. Hook 3 detik pertama

Satu klip satu hook. Hook yang baik memenuhi tiga syarat:

- Kalimat pertama adalah kalimat momen itu sendiri, diambil dari transkrip segmen berskor tertinggi. Jangan tulis kalimat baru yang tidak diucapkan di video.
- Visual bergerak di detik pertama. Subjek bergerak, dipotong, atau dibuka. Frame pertama yang diam adalah hook yang gagal.
- Satu janji konkret yang langsung dibuktikan di detik berikutnya. Contoh: "Kenapa 90 persen video gagal di tiga detik pertama?" lalu detik berikutnya langsung menjawab.

Pola hook yang boleh dipakai:

- Pertanyaan dari transkrip: "Kenapa 90 persen video gagal di tiga detik pertama?"
- Angka nyata dari momen: "Tiga detik ini menentukan apakah kamu lanjut."
- Kontras sebelum dan sesudah: "Klip ini 15 detik, sumbernya 30 detik."

Pola hook yang dilarang:

- "Kalian harus tahu ini" atau "Viral banget". Kalimat kosong tanpa isi.
- Logo, salam pembuka, atau nama toko di detik pertama. Semua itu pindah ke akhir atau dihapus.
- Janji yang tidak ada di klip, misalnya "cara dapat uang cepat" padahal klipnya tentang potong video.

Tampilkan hook sebagai teks besar sekaligus diucapkan bila ada suara. Perintah drawtext yang teruji di repo ini:

```bash
ffmpeg -i klip-vertikal.mp4 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='3 DETIK INI MENENTUKAN':fontsize=72:fontcolor=white:borderw=5:bordercolor=black:x=(w-text_w)/2:y=200:enable='between(t,0,3)'" -c:a copy klip-hook.mp4
```

Hasil nyata di VM ini: `klip-hook.mp4` 590855 byte dari `klip-vertikal.mp4` 563897 byte. Font DejaVu Sans Bold ditemukan lewat `fc-list`.

## 2. Judul klip

Judul ditulis sesudah klip selesai, bukan sebelumnya. Judul yang baik:

- Menyebut hasil atau isi yang benar-benar ada di klip, dengan kata yang dicari penonton.
- Panjang 40 sampai 60 karakter supaya tidak terpotong di feed.
- Satu klaim utama saja. Dua klaim dalam satu judul membuat penonton bingung memilih yang mana.

Contoh judul jujur dari momen yang sama:

- "Kenapa 90 persen video gagal di 3 detik pertama"
- "Potong video 30 detik jadi klip 15 detik"
- "Cara cepat ubah video landscape jadi vertikal"

## 3. Aturan kejujuran, tidak bisa ditawar

- Dilarang clickbait palsu. Janji di judul dan hook harus ada di isi klip. Bila judul berkata "cara tercepat", klip harus menunjukkan cara itu, bukan hanya menyebutnya.
- Dilarang klaim diskon, harga coret, atau promo yang tidak ada di halaman produk saat video dibuat. Harga selalu dari sumber nyata.
- Dilarang testimoni karangan, tangkapan layar ulasan palsu, dan angka hasil karangan, misalnya "terjual 10 ribu" tanpa data.
- Dilarang menjanjikan hasil yang tidak bisa dibuktikan demonya, seperti menyembuhkan, memutihkan, atau melipatgandakan uang.
- Produk yang belum pernah dicoba tidak boleh dibicarakan seolah sudah dicoba. Bila video hanya berbasis materi penjual, katakan "menurut halaman produknya" dan batasi klaim pada isi halaman itu.
- Bila fakta berubah, misalnya harga naik atau stok habis, keterangan video disunting atau videonya diturunkan, bukan dibiarkan menyesatkan.

## 4. Caption dan hashtag

- Caption satu sampai dua kalimat. Kalimat pertama mengulang manfaat utama dengan kata yang dicari penonton, kalimat kedua berisi satu ajakan yang sama dengan video.
- Hashtag 3 sampai 5: satu kategori, satu masalah atau kegunaan, satu nama produk atau topik, sisanya kata pencarian umum yang relevan. Daftar hashtag yang sama persis di semua video terlihat seperti spam.
- Satu ajakan saja per video. Dua ajakan berbeda dalam satu video membuat penonton tidak melakukan keduanya.
- Tulis di deskripsi bahwa tautan adalah tautan affiliate bila memang begitu. Kejujuran soal ini melindungi akun.
