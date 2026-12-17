# Ruang Lingkup dan Etika

Repo ini berisi skill otomasi yang legal dan bisa diaudit. Batas ini
mengikat semua skill dan contoh di repo ini.

## Yang boleh

- Mengambil data dari API publik resmi dengan kunci sendiri dan sesuai
  batas pemakaian penyedia.
- Mengambil halaman web yang mengizinkan lewat `robots.txt` dan syarat
  layanan, dengan jeda antar request dan User-Agent yang jujur.
- Mengotomasi akun dan berkas milik sendiri, dengan mode kering dulu
  dan log tiap aksi.
- Menyambung layanan lewat API resmi dengan auth yang aman.

## Yang tidak boleh

- Melewati proteksi bot, CAPTCHA, login, atau paywall, dengan cara apa
  pun, termasuk mengganti User-Agent, memakai proxy untuk menyamar,
  atau memakai akun orang lain.
- Mengambil data pribadi: nama, email, nomor telepon, alamat, atau
  data lain yang mengidentifikasi orang.
- Mengambil data berhak cipta, misalnya isi artikel, buku, foto, atau
  video, untuk disalin atau dijual ulang.
- Mengirim spam, membuat akun massal, atau membebani server target
  dengan request berlebih.
- Memakai contoh di repo ini untuk menargetkan situs yang melarang
  pengambilan data otomatis di syarat layanannya.

## Bila ragu

Bila tidak yakin sebuah target mengizinkan, anggap tidak mengizinkan.
Cari API resminya, minta izin tertulis, atau pakai data latihan milik
sendiri seperti `examples/scraping-legal/practice-site.html` di repo
ini. Bila sebuah sumber mengarah ke bypass proteksi atau pengambilan
data tanpa izin, buang sumber itu dan catat di `CURATION.md`.
