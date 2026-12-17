---
name: logo-sederhana
description: Pakai skill ini saat merancang logo sederhana untuk proyek, produk, atau komunitas, atau saat logo yang ada terlalu rumit, tidak terbaca di ukuran kecil, atau tidak punya varian. Mencakup bentuk, tipografi, varian, dan contoh logo nyata.
---

# Logo sederhana

Logo yang baik bekerja di ukuran 16 piksel dan di papan besar. Aturannya: satu ide, dua warna atau kurang, bentuk yang masih dikenali saat diperkecil.

## Langkah kerja

### 1. Tulis satu ide dalam satu kalimat

Contoh: "Kedai kopi pagi, hangat, cepat, untuk pekerja yang berangkat pagi". Bila ide butuh dua kalimat, logo akan butuh dua gambar. Potong sampai tinggal satu.

### 2. Pilih satu bentuk, bukan tiga

Ambil satu objek yang mewakili ide itu. Untuk kedai kopi: cangkir, biji kopi, atau matahari pagi. Jangan gabungkan ketiganya. Contoh di repo ini, `examples/logo-contoh/logo-kopi-pagi.svg`, memakai cangkir dengan uap yang membentuk matahari terbit. Satu bentuk, dua makna.

### 3. Buat dengan bentuk geometris dasar

Bangun logo dari lingkaran, persegi, dan segitiga. Bentuk geometris mudah diingat dan mudah digambar ulang. Hindari detail kecil seperti garis tipis dan gradasi, karena keduanya hilang saat logo diperkecil.

### 4. Contoh input ke output

Brief: logo kedai kopi bernama Kopi Pagi, dipakai di papan nama, kemasan, dan foto profil.

Proses:

- Ide: cangkir kopi dengan matahari terbit di atasnya.
- Bentuk: setengah lingkaran sebagai cangkir, tiga garis lengkung sebagai uap, setengah lingkaran kecil sebagai matahari.
- Warna: cokelat tua `#3B2314` untuk cangkir, oranye `#EA580C` untuk matahari, latar putih.
- Tipografi: nama ditulis dengan font Inter Bold, huruf kapital di awal tiap kata, tanpa efek.

Hasil: `examples/logo-contoh/logo-kopi-pagi.svg`. Buka berkas itu di browser untuk melihat hasilnya. Versi satu warna ada di `examples/logo-contoh/logo-kopi-pagi-mono.svg`.

### 5. Buat tiga varian wajib

- Varian warna penuh, untuk latar terang.
- Varian satu warna, untuk stempel, sablon, dan faks. Semua bentuk harus tetap terbaca dalam satu warna saja.
- Varian tanpa teks, untuk foto profil dan favicon. Bila bentuk tanpa teks tidak dikenali, bentuknya masih terlalu lemah.

### 6. Uji di ukuran kecil dan di latar gelap

Perkecil logo sampai 16 piksel. Bila bentuknya berubah menjadi noda, sederhanakan lagi. Letakkan di atas latar gelap. Bila ada bagian yang hilang, buat varian terang.

### 7. Tipografi

- Pakai satu font saja untuk logo. Font open source yang aman: Inter, dari google/fonts, lisensi OFL 1.1.
- Jangan memakai lebih dari dua gaya, misalnya Bold untuk nama dan Regular untuk tagline.
- Jangan menarik atau memampatkan huruf. Bila huruf tidak pas, ganti font, jangan mengubah bentuk huruf.

## Larangan

- Jangan meniru logo merek yang sudah ada, walau hanya "terinspirasi". Bentuk yang terlalu mirip tetap berisiko.
- Jangan memakai gambar hasil unduhan tanpa lisensi sebagai logo.
- Jangan memakai lebih dari tiga warna. Logo dengan banyak warna mahal dicetak dan sulit diingat.
- Jangan menaruh tagline di dalam logo utama. Tagline ditulis terpisah dan bisa dilepas.
