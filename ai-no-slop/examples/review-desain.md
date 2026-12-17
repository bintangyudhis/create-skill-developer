# Contoh Review: Desain

Desain yang direview: draf landing page "Taskflow", aplikasi manajemen tugas untuk tim kecil. Draf ini ditulis khusus sebagai bahan review di repo ini, supaya tiap temuan menunjuk ke elemen yang konkret. Isi draf diringkas di bawah, lalu tiap temuan menunjuk ke elemen itu.

## Draf yang direview

- Hero: latar gradient biru ke ungu di seluruh layar, headline putih "Kelola Tugasmu dengan Cara Revolusioner", badge kapsul "AI Powered" dengan titik berpendar di atas headline, dua tombol CTA "Get Started" dan "Learn More", keduanya gradient ungu.
- Bar logo: "Dipercaya oleh" dengan 5 logo perusahaan generik di bawah hero.
- Bagian fitur: 6 kartu identik, masing-masing ikon petir, judul, dan dua baris teks. Semua kartu berukuran, padding, dan bayangan yang sama.
- Bagian cara kerja: 3 langkah dengan ikon bulat dan angka 1, 2, 3.
- Bagian statistik: "10K+ pengguna, 99,9 persen uptime, 120+ negara".
- Bagian testimoni: 3 kartu testimoni dengan avatar generik dan nama "Sarah M., Product Manager".
- Bagian harga: 3 kolom, kolom tengah berlabel "Paling Populer" dengan border glow.
- FAQ: "Apakah data saya aman?", "Bisakah saya batalkan kapan saja?", "Apakah ada uji coba gratis?".
- Footer: 4 kolom Product, Company, Resources, Legal.
- Mode gelap: seluruh halaman gelap tanpa toggle ke mode terang.
- Tombol di navbar: "Fitur", "Harga", "Kontak". Bagian "Kontak" tidak ada di halaman.

## Temuan

| No | Lokasi | Temuan | Perbaikan |
|---|---|---|---|
| 1 | Hero | Gradient biru ke ungu di seluruh layar, tanpa alasan dari identitas merek | Ganti ke latar netral dengan satu aksen dari identitas Taskflow, gradient hanya bila memisahkan hierarki |
| 2 | Hero | Badge kapsul "AI Powered" dengan titik berpendar, mengulang isi headline | Hapus badge, headline berdiri sendiri |
| 3 | Hero | Headline memakai klaim "Revolusioner" tanpa bukti | Ganti dengan hal spesifik: "Semua tugas timmu di satu papan, selesai dalam 2 klik" |
| 4 | Hero | CTA generik "Get Started" dan "Learn More" | Ganti dengan aksi spesifik: "Buat papan pertamamu" dan "Lihat contoh papan" |
| 5 | Bar logo | Logo generik tanpa pelanggan nyata | Hapus bar logo sampai ada pelanggan nyata yang mengizinkan logonya tampil |
| 6 | Fitur | 6 kartu identik dengan ikon petir yang sama | Bedakan perlakuan sesuai bobot konten, ikon hanya yang relevan, fitur utama jadi lebar penuh |
| 7 | Cara kerja | Selalu 3 langkah dengan ikon bulat | Tampilkan proses asli Taskflow apa adanya, bila 4 langkah maka 4 langkah |
| 8 | Statistik | Angka tanpa sumber: "10K+ pengguna, 99,9 persen uptime, 120+ negara" | Hapus seluruh baris statistik sampai ada data nyata |
| 9 | Testimoni | Avatar generik dan nama yang tidak bisa dicek | Hapus bagian testimoni sampai ada pelanggan nyata |
| 10 | Harga | Kolom tengah selalu disorot sebagai "Paling Populer" | Sorot hanya bila ada alasan nyata, contohnya paket yang paling banyak dibeli menurut data |
| 11 | FAQ | Pertanyaan template yang tidak spesifik untuk Taskflow | Hapus FAQ, atau isi dengan pertanyaan nyata dari pengguna Taskflow |
| 12 | Footer | 4 kolom template tanpa variasi | Susun footer dari struktur konten Taskflow yang sebenarnya |
| 13 | Tema | Seluruh halaman gelap tanpa alasan dan tanpa toggle | Pilih tema dari identitas produk, atau bangun toggle terang dan gelap yang keduanya berfungsi |
| 14 | Navbar | Tautan "Kontak" mengarah ke bagian yang tidak ada | Hapus tautan, atau buat bagian kontak yang nyata |
| 15 | Struktur | Urutan bagian sama persis dengan template landing page umum | Susun ulang mengikuti narasi Taskflow, dan ubah ritme tiap bagian |

## Hasil

- Jumlah temuan: 15.
- Lolos: tidak. Draf ini gagal di hampir semua baris checklist bagian C.
- Perbaikan yang paling penting dulu: hapus statistik dan testimoni palsu (temuan 8 dan 9), ganti gradient dan CTA (temuan 1, 3, 4), lalu susun ulang struktur (temuan 15).
- Arah yang disarankan untuk draf ulang: landing page untuk tim kecil yang benci rapat status, bahasa visual kertas dan tinta dengan satu aksen hijau, dial ENERGY 2, RHYTHM 2, MOTION 1.
