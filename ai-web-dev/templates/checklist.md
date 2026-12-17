# Checklist Performa, SEO, dan Aksesibilitas

Isi sebelum rilis. Tiap butir dijawab lolos, gagal, atau tidak berlaku dengan alasan. Butir gagal menghentikan rilis.

## Performa

- [ ] Build produksi lolos tanpa error
- [ ] Gambar memakai format modern dan ukuran yang sesuai tampilan
- [ ] Tidak ada pustaka besar yang dimuat tapi tidak dipakai
- [ ] Font tidak memblokir render halaman pertama
- [ ] Halaman utama terasa cepat di koneksi lambat (uji throttling)

## SEO

- [ ] Tiap halaman punya `title` yang unik dan deskriptif
- [ ] Tiap halaman punya meta description
- [ ] Open Graph dan Twitter card terisi untuk halaman utama
- [ ] URL bersih dan bisa dibaca manusia
- [ ] `sitemap.xml` dan `robots.txt` ada dan benar

## Aksesibilitas

- [ ] Kontras teks dan latar minimal 4.5 banding 1 untuk teks isi
- [ ] Semua aksi bisa dipakai dengan keyboard saja
- [ ] Fokus keyboard terlihat jelas
- [ ] Gambar punya `alt` yang bermakna, gambar dekoratif memakai `alt` kosong
- [ ] Form punya label, pesan error terbaca screen reader
- [ ] Heading berurutan tanpa lompat level

## Fungsional

- [ ] Alur utama diuji dari awal sampai akhir di URL pratinjau
- [ ] Status kosong, loading, dan error tampil dengan benar
- [ ] Tidak ada teks lorem ipsum atau data contoh di produksi
- [ ] Tidak ada secret, token, atau kunci API di kode dan commit

## Hasil

- Tanggal periksa:
- Diperiksa oleh:
- Butir gagal (bila ada):
