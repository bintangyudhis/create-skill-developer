---
name: anti-slop-frontend
description: "Deteksi dan hapus ciri khas hasil AI generik di UI dan teks web: gradien ungu, kartu seragam, copywriting klise. Pakai saat hasil kerja AI terasa templated, atau sebelum rilis untuk audit tampilan."
---

# Anti-Slop Frontend

Diadaptasi dari skill lokal Yudhis: antislop, antislop-ui, hallmark, kill-ai-slop. Disederhanakan dan ditulis ulang, bukan disalin mentah.

## Daftar ciri yang harus dihapus

### Visual

- Gradien ungu ke biru sebagai latar utama, terutama di hero.
- Kartu dengan ikon emoji dan teks yang strukturnya sama semua.
- Judul dengan kata yang diberi warna gradien atau miring serif di tengah kalimat.
- Bayangan ungu, titik status berpendar, spinner berdenyut.
- Ikon yang semuanya dari satu set generik tanpa penyesuaian brand.
- Latar dengan bentuk blob dan garis gelombang dekoratif.

### Teks

- Pola "bukan sekadar X, tapi Y" dan variannya.
- Kata sifat kosong: revolusioner, mutakhir, luar biasa, tanpa batas, mulus.
- Judul yang mengklaim tanpa bukti: "Solusi terbaik untuk semua kebutuhan Anda".
- Tiga kartu fitur dengan judul yang bisa ditukar antar produk apa pun.
- Emoji di judul, tombol, dan label.

### Struktur

- Hero, tiga kartu fitur, testimoni, harga, footer. Urutan ini tanpa alasan produk adalah template.
- Bagian yang ada hanya karena template menyediakannya, bukan karena pengguna membutuhkannya.

## Langkah audit

1. Buka halaman dan tangkap layar penuh.
2. Tandai tiap ciri dari daftar di atas. Tulis daftarnya, jangan langsung memperbaiki.
3. Untuk tiap ciri, ganti dengan pilihan yang spesifik untuk produk ini. Contoh: gradien ungu diganti warna brand, kartu fitur generik diganti satu contoh nyata pemakaian.
4. Periksa teks: tiap klaim harus punya bukti di halaman yang sama. Klaim tanpa bukti dihapus atau diganti data nyata.
5. Bandingkan sebelum dan sesudah. Bila sesudah masih bisa tertukar dengan situs lain, ulangi dari langkah 2.

## Aturan perbaikan

- Jangan ganti satu klise dengan klise lain. Gradien ungu diganti gradien biru tetap slop.
- Spesifik mengalahkan cantik. Satu foto produk nyata mengalahkan tiga ilustrasi generik.
- Bila tidak ada bukti untuk sebuah klaim, hapus klaimnya. Jangan mengarang testimoni atau angka.

## Contoh input ke output

Input:

```text
Audit landing page ini: hero gradien ungu, judul "Platform Revolusioner
untuk Semua Kebutuhan Digital Anda", tiga kartu fitur dengan ikon emoji.
```

Output yang diharapkan:

- Daftar temuan: gradien ungu di hero, klaim revolusioner tanpa bukti, tiga kartu fitur generik, emoji di ikon kartu.
- Perbaikan: hero memakai warna brand dan satu foto produk nyata, judul diganti "Kelola 3 cabang warnet dari satu dasbor" dengan angka nyata, kartu fitur diganti tiga contoh pemakaian nyata dengan data, emoji diganti ikon garis sederhana.
- Hasil akhir: halaman yang tidak bisa tertukar dengan template gratis.
