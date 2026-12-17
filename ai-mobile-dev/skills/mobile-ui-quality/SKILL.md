---
name: mobile-ui-quality
description: Rancang UI mobile yang tidak generik di Jetpack Compose dan Flutter: palet, tipografi, layout, komponen, state kosong dan error, serta aksesibilitas. Pakai saat merancang layar baru, saat tampilan hasil AI terlihat seperti template bawaan, atau saat memperbaiki hierarki visual dan jarak antar elemen.
---

# Kualitas UI Mobile

## Prinsip

1. Satu layar satu tugas utama. Tugas itu terlihat dalam 1 detik pertama.
2. Jarak dan ukuran konsisten. Jangan pakai angka acak untuk padding dan radius.
3. Warna punya peran. Satu warna aksen untuk aksi utama, bukan lima warna terang sekaligus.
4. Teks ditulis seperti manusia bicara, bukan seperti label sistem.
5. State kosong, loading, dan error dirancang, bukan dibiarkan kosong.

## Palet dan tipografi

- Pilih satu warna primer, satu warna permukaan, dan satu warna teks. Aksen hanya untuk tombol utama.
- Tipografi maksimal tiga ukuran: judul layar, judul kartu, dan isi.
- Jangan pakai gradasi ungu biru bawaan template AI. Itu ciri paling gampang dikenali.
- Kontras teks terhadap latar minimal 4.5 banding 1 untuk teks isi.

## Layout

- Lebar konten penuh di HP, tapi jangan bentangkan kartu sampai tepi tanpa padding.
- Jarak antar kartu sama di semua layar. Tetapkan token jarak: 8, 16, 24.
- Tombol utama di bawah, mudah dijangkau jempol. Aksi berbahaya jauh dari tombol utama.
- Daftar panjang memakai lazy list, bukan kolom yang merender semua item sekaligus.

## Komponen

- Satu komponen tombol utama dipakai di semua layar. Jangan buat variasi baru per layar.
- Kartu punya satu gaya bayangan dan satu radius.
- Input punya label, hint, dan pesan error yang jelas.
- Ikon punya arti yang sama di semua layar. Jangan ganti arti ikon di tengah jalan.

## State layar

Tiap layar punya empat wujud yang dirancang:

| State | Isi |
|---|---|
| Loading | Skeleton atau indikator, bukan layar putih |
| Data | Daftar atau detail seperti biasa |
| Kosong | Ilustrasi sederhana dan satu kalimat ajakan plus tombol aksi |
| Error | Kalimat yang jelas plus tombol coba lagi |

## Aksesibilitas

- Target sentuh minimal 48 dp.
- Semua gambar informatif punya deskripsi. Gambar hiasan diberi null.
- Jangan sampaikan info hanya lewat warna. Tambah teks atau ikon.
- Periksa layar dengan TalkBack atau VoiceOver sebelum rilis.

## Contoh input ke output

Input:

```text
Pakai skill mobile-ui-quality. Rancang ulang layar daftar catatan
aplikasi ini agar tidak terlihat seperti template.
```

Output yang benar:

```text
Perubahan:
- Judul layar "Catatan" dengan satu tombol tambah di kanan bawah (FAB)
- Kartu catatan: judul 16sp, isi 14sp dua baris, tanggal 12sp abu
- Jarak kartu 12dp, radius 16dp, tanpa bayangan tebal
- State kosong: teks "Belum ada catatan" dan tombol "Tulis catatan pertama"
- State error: teks "Tidak bisa memuat catatan" dan tombol "Coba lagi"
- Warna aksen hanya di FAB dan tombol utama, bukan di semua teks

Yang dihapus:
- Gradasi ungu biru di header
- Tiga warna aksen berbeda di satu layar
```

## Ciri hasil AI generik yang harus dibuang

- Gradasi ungu biru dan kartu kaca di mana mana
- Judul bombastis seperti "Selamat datang di pengalaman luar biasa"
- Lima tombol dengan gaya berbeda di satu layar
- Placeholder Lorem ipsum yang lolos ke build
- Emoji sebagai pengganti ikon
