---
name: tulis-anti-slop
description: "Tulis teks yang langsung dan spesifik tanpa pola generik hasil AI. Pakai saat menulis atau mengedit teks apa pun: laporan, dokumentasi, landing page, email, atau pesan. Tangkap pembuka dan penutup klise, kata hiasan, daftar yang tidak perlu, klaim tanpa bukti, dan kalimat berbelit, lalu perbaiki ke versi yang bisa dicek."
---

# Tulis Anti Slop

Tulisan yang bagus langsung ke isi. Pembaca tahu apa yang terjadi, berapa angkanya, dan apa langkah berikut, tanpa membaca basa-basi dulu. Skill ini menangkap pola yang paling sering muncul di teks hasil generate, lalu memberi perbaikan konkret untuk tiap pola. Setiap pola punya bentuk yang sama: pola, alasan, contoh buruk, contoh baik.

Aturan ini berlaku untuk semua teks yang kamu tulis, termasuk dokumen di repo ini.

## Cara pakai

1. Baca teks yang mau diperiksa dari awal sampai akhir sebelum mengubah apa pun.
2. Tandai tiap pola di bawah yang muncul, dengan kutipan barisnya.
3. Perbaiki satu pola satu kali, mulai dari yang paling merusak kepercayaan: klaim tanpa bukti dulu, baru gaya bahasa.
4. Setelah perbaikan, baca ulang. Bila satu kalimat masih butuh penjelasan panjang untuk dibela, potong kalimat itu.

## Larangan keras

- Karakter em dash (U+2014) dan karakter en dash (U+2013) dilarang di semua teks. Pakai koma, titik, titik dua, atau tanda kurung.
- Titik koma seminimal mungkin.
- Tanpa emoji di teks, kecuali pengguna memintanya secara eksplisit.
- Tanpa kata marketing hasil generate. Daftar kata ada di pola Kata Hiasan di bawah.

## Pola 1: Pembuka dan penutup klise

- **Pola:** kalimat pembuka yang mengumumkan apa yang akan ditulis, dan penutup yang menanyakan apakah pembaca butuh bantuan lagi. Contoh pembuka: "Mari kita bahas", "Pada artikel ini kita akan menjelajahi", "Tanpa basa-basi lagi". Contoh penutup: "Semoga membantu", "Beri tahu saya bila ada pertanyaan", "Apakah kamu mau saya kembangkan lagi".
- **Alasan:** pembuka seperti itu menunda isi dan menandai teks sebagai hasil tempel dari output chat. Penutup seperti itu adalah artefak percakapan, bukan bagian teks.
- **Buruk:**
  > Mari kita bahas cara kerja caching di Next.js. Pada artikel ini kita akan menjelajahi berbagai lapisan cache yang ada. Semoga membantu! Beri tahu saya bila kamu mau penjelasan yang lebih dalam.
- **Baik:**
  > Next.js menyimpan cache di tiga lapisan: memoization request, data cache, dan router cache.

## Pola 2: Kata hiasan

- **Pola:** kata kerja dan kata sifat abstrak yang terdengar mengesankan tanpa memberi isi: unlock, elevate, empower, delve, showcase, testament, landscape, journey, robust, game-changer, next-level, seamless, cutting-edge, revolutionary, luar biasa, sangat menarik, dengan bangga, tentunya, era baru, terobosan.
- **Alasan:** kata-kata ini jauh lebih sering muncul di teks mesin daripada di teks manusia. Kata itu menandai niat untuk mengesankan, bukan niat untuk memberi informasi.
- **Buruk:**
  > Unlock kekuatan kolaborasi seamless untuk membawa perjalanan timmu ke level berikutnya.
- **Baik:**
  > Kerja dengan timmu di satu ruang yang sama.

## Pola 3: Klaim besar tanpa bukti

- **Pola:** "masa depan X", "momen penting", "revolusi", "terbaik di kelasnya", "dipercaya ribuan tim", "terdepan di industri", tanpa nama, angka, atau sumber yang bisa dicek.
- **Alasan:** klaim tanpa bukti adalah pengakuan. Klaim itu mengisi ruang yang seharusnya diisi nama pelanggan nyata, angka nyata, atau contoh nyata.
- **Buruk:**
  > Platform kami menandai momen penting dalam evolusi produktivitas tim dan dipercaya ribuan tim di seluruh dunia.
- **Baik:**
  > Platform kami memangkas waktu rapat status tim dari 5 jam jadi 2 jam per minggu, diukur dari 12 tim yang memakai versi beta sejak Maret 2026.
- **Bila tidak ada bukti:** potong klaimnya. Teks tanpa klaim lebih baik daripada teks dengan klaim karangan.

## Pola 4: Daftar yang tidak perlu

- **Pola:** daftar bullet untuk isi yang sebenarnya satu atau dua kalimat, daftar bernomor untuk langkah yang tidak berurutan, dan daftar yang mengulang isi paragraf di atasnya.
- **Alasan:** daftar adalah alat untuk isi yang memang berbentuk daftar: langkah berurutan, pilihan yang harus dibandingkan, atau syarat yang harus dicek satu per satu. Daftar untuk isi biasa memecah bacaan tanpa alasan.
- **Buruk:**
  > Manfaat produk kami:
  > - Produk kami cepat.
  > - Produk kami aman.
  > - Produk kami mudah dipakai.
- **Baik:**
  > Produk kami menjawab dalam 120 ms, memakai enkripsi ujung ke ujung, dan bisa dipakai tanpa pelatihan.

## Pola 5: Kalimat berbelit dan pasif tanpa pelaku

- **Pola:** kalimat panjang dengan anak kalimat bertumpuk, dan kalimat pasif yang menghapus siapa yang bertindak: "keputusan telah diambil", "halaman telah diperbarui", "kesalahan telah terjadi".
- **Alasan:** model tidak tahu siapa pelakunya, jadi ia menulis menghindar. Tim yang mengerjakan tahu siapa pelakunya dan menyebutnya. Menghapus pelaku juga menghapus tanggung jawab dari kalimat.
- **Buruk:**
  > Keputusan telah diambil untuk menghentikan tier gratis karena pertimbangan yang telah dilakukan secara menyeluruh oleh pihak terkait.
- **Baik:**
  > Tim produk menghentikan tier gratis karena biayanya 4 kali lipat dari pendapatan tier itu.

## Pola 6: Pembuka sok jujur dan penanda palsu

- **Pola:** "Sejujurnya", "Jujur saja", "Begini masalahnya", "Real talk", "Pada intinya", "Yang benar-benar penting adalah", "Pertanyaan sebenarnya adalah". Juga penanda seperti "Mari kita selami", "Yang perlu kamu tahu", "Tanpa basa-basi".
- **Alasan:** orang yang jujur biasanya langsung menyampaikan isinya. Jeda teatrikal sebelum isi biasa adalah keintiman yang dibuat-buat. Mengumumkan apa yang akan dilakukan, bukan melakukannya, adalah komentar meta yang memperlambat pembaca.
- **Buruk:**
  > Sejujurnya, pada intinya yang benar-benar penting adalah kecepatan timmu. Mari kita selami apa artinya.
- **Baik:**
  > Kecepatan timmu tergantung pada seberapa cepat perubahan bisa digabung ke main.

## Pola 7: Atribusi kabur

- **Pola:** "Para ahli berkata", "Pengamat industri", "Orang-orang melaporkan", "Analis terkemuka percaya", tanpa nama siapa pun.
- **Alasan:** atribusi itu ada supaya klaim tanpa sumber terasa berwibawa. Bila otoritasnya nyata, sebut namanya. Bila tidak, klaim itu tidak pantas memakai kostum.
- **Buruk:**
  > Para ahli berkata pendekatan ini meningkatkan konversi secara dramatis.
- **Baik:**
  > Potong kalimatnya, atau tulis dengan sumber nyata: "Studi Nielsen Norman Group 2024 mencatat pendekatan ini menaikkan konversi 11 persen pada 40 situs yang diuji." Hanya bila studi dan angkanya nyata dan kamu sudah mengeceknya.

## Pola 8: Penekanan huruf kapital dan tebal berlebihan

- **Pola:** satu kalimat atau frasa penuh HURUF KAPITAL di tengah paragraf untuk memaksa penekanan, dan kata yang ditebalkan di hampir setiap baris.
- **Alasan:** kapital sebagai penekanan adalah alat tumpul yang dipakai model untuk membuat urgensi palsu, bukan menulis penekanan ke dalam kalimat. Tebal di mana-mana sama dengan tebal di mana-mana tidak ada.
- **Buruk:**
  > Peluncuran sudah siap dan KITA HARUS BERGERAK SEKARANG sebelum jendela ini tertutup.
- **Baik:**
  > Peluncuran sudah siap. Bila kita tidak merespons hari ini, pelanggan akan memilih kompetitor.

## Pola 9: Penutup generik dan kesimpulan pengisi

- **Pola:** paragraf penutup yang hanya mengulang isi tanpa menambah apa pun: "Kesimpulannya, produk ini menawarkan banyak manfaat", "Dengan demikian, jelas bahwa pendekatan ini penting", "Secara keseluruhan, ini adalah langkah maju".
- **Alasan:** kesimpulan yang hanya merangkum ulang adalah pengisi. Pembaca sudah membaca isinya. Penutup yang berguna memberi langkah berikut atau keputusan yang harus diambil.
- **Buruk:**
  > Kesimpulannya, caching adalah bagian penting dari aplikasi modern dan menawarkan banyak manfaat bagi pengembang dan pengguna.
- **Baik:**
  > Mulai dari data cache untuk halaman yang jarang berubah, lalu tambah router cache bila navigasi terasa lambat. Ukur dulu, jangan aktifkan semuanya sekaligus.

## Yang bukan larangan

Jangan mensterilkan teks sampai tidak ada suara. Teks tanpa suara sama jelasnya sebagai hasil mesin seperti teks penuh pola AI. Bila pengguna memberi suara atau gaya tertentu, pertahankan. Aturan di atas menangkap pola mesin, bukan kepribadian penulis.

Tanda manusia yang dipertahankan: kalimat pendek yang patah, pilihan kata yang spesifik untuk bidangnya, contoh nyata dengan nama dan angka, dan pendapat yang tegas dan bisa diperdebatkan.

## Checklist

Jalankan ini sebelum mengirim teks apa pun. Semua jawaban harus ya:

- [ ] Teks langsung ke isi tanpa pembuka yang mengumumkan isi dan tanpa penutup yang menanyakan bantuan lagi.
- [ ] Tidak ada kata dari daftar kata hiasan di Pola 2.
- [ ] Setiap klaim dan angka punya sumber yang bisa dicek, atau klaimnya sudah dipotong.
- [ ] Tidak ada daftar bullet atau bernomor yang isinya sebenarnya satu atau dua kalimat biasa.
- [ ] Setiap kalimat pasif menyebut pelakunya, atau sudah diubah ke kalimat aktif.
- [ ] Tidak ada pembuka sok jujur, penanda palsu, dan atribusi kabur.
- [ ] Tidak ada huruf kapital untuk penekanan dan tidak ada tebal yang berlebihan.
- [ ] Penutup memberi langkah berikut atau keputusan, bukan ringkasan ulang.
- [ ] Tidak ada karakter em dash, en dash, dan emoji di seluruh teks.
