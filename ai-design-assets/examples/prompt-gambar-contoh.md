# Contoh prompt gambar: gagal dan diperbaiki

Contoh ini berupa teks prompt saja. Gambar hasil generate tidak disertakan, karena repo ini tidak menjalankan generator gambar di VM. Ikuti langkah perbaikan di `skills/prompt-gambar-konsisten/SKILL.md` untuk menghasilkan gambarnya sendiri.

## Contoh 1: ikon kategori keuangan

Brief: ikon kategori untuk aplikasi keuangan, gaya flat, palet biru dan putih.

Prompt gagal:

```
ikon dompet yang bagus, modern, keren
```

Hasilnya: tiap percobaan beda gaya, ada yang realistis, ada yang kartun, warna acak. Tidak bisa dipakai sebagai satu set.

Prompt diperbaiki:

```
Flat vector icon of a wallet, front view, centered, solid shapes, no outline, no text, colors #2563EB and #FFFFFF only, plain #EFF6FF background, square 1 to 1
```

Yang berubah: gaya ditulis jelas, palet ditulis sebagai kode warna, komposisi ditulis lengkap. Hasil yang diharapkan: satu ikon dompet, bentuk padat, dua warna saja, siap dipakai berdampingan dengan ikon lain dari set yang sama.

## Contoh 2: ilustrasi hero

Brief: ilustrasi hero untuk landing page kursus bahasa Inggris, tampil di layar lebar.

Prompt gagal:

```
ilustrasi orang belajar bahasa Inggris
```

Hasilnya: subjek benar, tapi gaya berubah tiap percobaan dan ada teks Inggris yang salah eja di dalam gambar.

Prompt diperbaiki:

```
Flat vector illustration, solid shapes, no gradients, no text, colors #2563EB, #DBEAFE, #1E293B, #FFFFFF, a young woman reading a book at a desk, soft daylight from the left, centered subject, plain background, 16 to 9
```

Yang berubah: gaya dan palet dikunci, teks dilarang, komposisi dan rasio ditulis. Teks di dalam gambar tetap harus diperiksa, karena generator sering salah mengeja walau sudah dilarang.

## Contoh 3: foto produk

Brief: foto produk botol minum untuk toko online, latar putih, tampil sebagai kartu.

Prompt gagal:

```
foto botol minum yang estetik
```

Hasilnya: latar bermacam-macam, ada bayangan keras, ada logo merek lain yang ikut muncul.

Prompt diperbaiki:

```
Studio product photo of a matte white water bottle, centered, front view, plain white background, soft diffused light, no shadow, no text, no logo, square 1 to 1
```

Yang berubah: latar, cahaya, dan larangan ditulis. Bila tetap muncul logo, itu tanda prompt perlu kata "no logo" yang lebih tegas atau subjeknya diganti.
