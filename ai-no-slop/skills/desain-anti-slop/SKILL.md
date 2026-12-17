---
name: desain-anti-slop
description: "Bangun atau periksa desain antarmuka yang punya arah estetika jelas dan tidak terlihat seperti hasil generate. Pakai saat membangun atau mengedit situs, aplikasi web, atau tampilan apa pun, dan saat mengaudit halaman yang terasa seperti template. Tangkap gradient ungu generik, font default tanpa alasan, kartu seragam, layout template, ikon generik, dan klaim palsu, lalu ganti dengan keputusan yang punya alasan tertulis."
---

# Desain Anti Slop

Desain yang bagus punya identitas yang bisa dijelaskan dalam satu kalimat. Bila logo dan nama produk diganti, desain itu tetap terasa milik produk yang sama, itu identitas. Bila desain itu bisa jadi milik produk apa saja, itu template.

Skill ini adalah filter, bukan panduan gaya. Skill ini tidak memaksakan warna, font, atau layout tertentu. Skill ini menahan setiap keputusan visual pada satu tes: apa yang dilayani teknik ini. Bila jawabannya hanya "kelihatan seperti AI" atau "kelihatan aman", teknik itu harus pergi atau dikerjakan ulang.

## Cara pakai

1. Tetapkan arah dulu sebelum membangun. Tulis satu baris arah: jenis halaman, audiens, bahasa visual, dan tiga dial di bawah. Bila tidak ada arah dan pengguna tidak bisa ditanya, beri label "draf tanpa arah" dan pakai dial ENERGY 1, RHYTHM 1, MOTION 1. Jangan pernah membangun tanpa arah lalu diam-diam jatuh ke default yang steril.
2. Bangun atau audit dengan pola di bawah. Setiap teknik yang dipakai harus punya alasan satu baris yang tertulis.
3. Sebelum menyerahkan hasil, jalankan gerbang di akhir skill ini.

## Tiga dial

Setiap desain menetapkan tiga dial secara eksplisit. Dial menjawab seberapa keras desain menyapa, seberapa banyak bagian berubah satu sama lain, dan seberapa banyak gerak yang dipakai.

| Dial | 1 (Tenang) | 2 (Seimbang) | 3 (Berani) |
|---|---|---|---|
| ENERGY | Linear, GOV.UK | Stripe, Vercel | Portofolio agensi, Awwwards |
| RHYTHM | Grid seragam, bisa ditebak | Konsisten dengan beberapa patahan | Asimetris, komposisi campuran |
| MOTION | Hanya hover | Scroll reveal, transisi | Parallax, pin, koreografi |

Nama di tabel adalah patokan rasa untuk menilai nilai dial, bukan hal yang ditiru.

## Pola 1: Gradient ungu generik

- **Pola:** gradient biru ke ungu, biru ke cyan, atau ungu ke pink sebagai warna utama, glow warna di seluruh halaman, skema ungu dan hitam, aksen neon, blok pastel, atau orb radial blur di belakang hero.
- **Alasan:** ini perlakuan warna yang paling sering muncul di data latih. Ia menandai "tidak ada identitas merek", bukan "ini palet kami".
- **Buruk:** hero dengan latar gradient biru ke ungu, teks putih di atasnya, tiga kartu fitur dengan border glow ungu, dan tombol gradient yang sama.
- **Baik:** palet diambil dari identitas produk: satu warna netral dasar, satu warna inti, satu aksen. Gradient hanya dipakai bila memisahkan satu tingkat hierarki dari tingkat lain, dan alasannya ditulis. Contoh: latar putih, teks hitam, satu aksen biru tua hanya pada tautan dan tombol utama.

## Pola 2: Font default tanpa arah

- **Pola:** font dipilih karena itu pilihan default model (Inter, Space Grotesk, Geist) tanpa alasan, heading monospace besar hanya demi estetika terminal, dan label huruf kapital dengan spasi huruf yang ekstrem.
- **Alasan:** tipografi harus meningkatkan keterbacaan dan mencerminkan karakter produk. Font default tanpa alasan adalah keputusan yang tidak dibuat.
- **Buruk:** semua heading memakai Inter tebal dengan label "FITUR KAMI" di atasnya dalam huruf kapital dengan tracking lebar.
- **Baik:** satu pasangan font dengan alasan tertulis, contoh: "Serif untuk judul karena produk ini majalah budaya, sans untuk isi karena dibaca panjang di layar kecil." Bila tidak ada alasan, pakai satu font sistem dan jangan pura-pura itu pilihan desain.

## Pola 3: Kartu seragam dan layout template

- **Pola:** semua kartu fitur berukuran, tinggi, ikon, layout, dan padding yang sama. Urutan bagian yang selalu sama: hero, subtitle, 2 CTA, screenshot, grid fitur, testimoni, FAQ, CTA, footer. Bento grid sebagai layout default. "How It Works" selalu 3 langkah dengan ikon bulat dan angka. Bar logo "Dipercaya oleh" di bawah hero. Kartu harga tengah selalu disorot. Footer 4 kolom Product, Company, Resources, Legal tanpa variasi.
- **Alasan:** urutan dan bentuk itu adalah default data latih, bukan narasi produk. Bagian muncul karena template memilikinya, bukan karena konten membutuhkannya.
- **Buruk:** landing page dengan hero, 6 kartu fitur yang identik, 3 langkah cara kerja, bar logo generik, dan 3 kolom harga dengan kolom tengah berlabel "Paling Populer".
- **Baik:** struktur dibangun dari kebutuhan konten. Produk tanpa testimoni tidak punya bagian testimoni. Fitur utama mendapat perlakuan lebar penuh, fitur pendukung jadi daftar. Proses asli yang 5 langkah ditampilkan sebagai 5 langkah, bukan dipaksa jadi 3. Bila RHYTHM bernilai 3, bagian-bagian visibel berbeda satu sama lain.

## Pola 4: Dekorasi tanpa makna

- **Pola:** glassmorphism di navbar, kartu, modal, dan sidebar sekaligus. Bayangan besar di semua komponen. Glow di kartu, tombol, ikon, badge, latar, dan border sekaligus. Grid latar, garis blueprint, atau dot grid tanpa kaitan dengan identitas. Ikon generik Sparkle, Star, Magic, Lightning, Diamond, Robot sebagai ikon fitur. Ikon dari satu pustaka yang sama di semua tempat. Badge kapsul berisi "AI Powered", "Beta", "New". Badge eyebrow di atas H1 yang mengulang isi headline. Panah kecil di hampir setiap tombol. Garis warna tipis di kiri kartu. Titik status berpendar.
- **Alasan:** dekorasi adalah sinyal. Bila semua elemen memakai sinyal yang sama, tidak ada yang memberi sinyal. Dosis yang berlebihan adalah tanda tercepat bahwa desain dibuat mesin.
- **Buruk:** navbar blur, kartu blur, modal blur, semua tombol ber-glow, setiap kartu punya ikon petir dan badge kapsul "AI Powered".
- **Baik:** satu aksen yang disengaja di satu momen kunci. Kaca hanya di 1 sampai 2 elemen. Glow hanya di 1 sampai 2 elemen penting sebagai aksen fokus. Ikon hanya dipakai bila benar-benar relevan dengan isinya, dan relevansinya ditulis. Bila tidak ada ikon yang cocok, tidak pakai ikon.

## Pola 5: Klaim dan angka palsu

- **Pola:** statistik tanpa sumber ("10 ribu pengguna", "uptime 99,9 persen", "500 juta request"), testimoni dengan avatar AI dan nama acak, klaim keamanan ("SOC 2", "ISO 27001", "300 persen lebih cepat") tanpa bukti, logo pelanggan generik, FAQ template yang tidak spesifik untuk produk.
- **Alasan:** bukti lebih penting daripada klaim. Bagian yang diisi angka karangan merusak kepercayaan lebih parah daripada bagian yang kosong.
- **Buruk:** baris statistik "10K+ pengguna, 99,9 persen uptime, 120+ negara" dan tiga testimoni dengan foto avatar generik di bawah hero.
- **Baik:** tidak ada angka bila tidak ada data nyata. Testimoni hanya dari pelanggan nyata yang bisa dicek, lengkap dengan nama dan peran asli. FAQ hanya berisi pertanyaan yang benar-benar ditanyakan pengguna produk itu.

## Pola 6: Elemen yang tidak berfungsi

- **Pola:** tombol yang tidak melakukan apa pun, tautan navbar ke bagian yang tidak ada, dropdown yang tidak terbuka, formulir yang tidak bisa dikirim, toggle tema yang hanya mengubah satu mode, dan UI yang hanya dirancang untuk kondisi ideal tanpa state kosong, loading, dan error.
- **Alasan:** elemen interaktif yang mati adalah cacat, bukan dekorasi. UI yang hanya bagus di screenshot belum siap dipakai.
- **Buruk:** tombol "Pelajari lebih lanjut" tanpa tujuan, tautan "Fitur" di navbar yang tidak mengarah ke bagian mana pun, dan halaman daftar yang kosong tanpa pesan apa pun saat belum ada data.
- **Baik:** setiap tombol punya aksi nyata: tautan ke bagian yang ada, modal yang bisa dibuka dan ditutup dengan Escape, formulir yang memberi umpan balik setelah dikirim, dan tiga state untuk setiap tampilan data: kosong, loading, dan error.

## Pola 7: Aksesibilitas yang diabaikan

- **Pola:** teks abu-abu muda di atas latar abu-abu, teks putih di atas gradient yang terang di sebagian area, outline fokus yang dihapus tanpa pengganti, UI yang hanya bisa dipakai dengan mouse, target ketuk di bawah 44px, dan teks yang tidak bisa di-zoom.
- **Alasan:** desain yang tidak bisa dipakai semua orang adalah desain yang belum selesai. Kontras dan keyboard bukan tambahan.
- **Buruk:** teks isi abu-abu muda dengan rasio kontras 3,2 banding 1, tombol 28px yang rapat, dan `outline: none` tanpa indikator fokus pengganti.
- **Baik:** teks normal minimal 4,5 banding 1 dan teks besar minimal 3 banding 1. Semua elemen interaktif bisa dijangkau Tab dan diaktifkan Enter atau Space, dengan indikator fokus yang jelas. Target ketuk minimal 44px. Umpan balik tidak hanya lewat warna.

## Pola 8: Mobile sebagai pikiran terakhir

- **Pola:** overflow horizontal, kartu terpotong di luar layar, navbar yang bertabrakan, teks keluar dari wadahnya, padding besar yang kosong di layar kecil, grid kolom tetap yang tidak runtuh, dan interaksi yang hanya bisa hover.
- **Alasan:** layout mobile harus sempurna, bukan tambahan. Responsif adalah bagian dari desain.
- **Buruk:** grid 3 kolom dengan lebar tetap 320px per kolom di layar 360px, sehingga halaman bisa digeser ke samping.
- **Baik:** kolom runtuh jadi satu di layar kecil, teks tidak keluar dari wadah, navbar berubah jadi menu yang bisa dibuka dan ditutup, dan semua interaksi hover punya padanan ketuk.

## Variasi struktur

Dua halaman yang dibangun dengan skill ini untuk dua brief yang berbeda tidak boleh berbagi ritme hero, 3 fitur, CTA, footer yang sama. Variasi struktur lebih penting daripada variasi visual. Ganti penempatan heading, ganti ritme bagian, dan biarkan konten menentukan komposisi. Jangan salin tampilan produk populer tanpa diminta.

## Gerbang sebelum menyerahkan hasil

Jalankan ini sebelum hasil diserahkan. Semua jawaban harus ya:

- [ ] Setiap teknik visual punya alasan satu baris yang tertulis.
- [ ] Palet aktif maksimal 2 sampai 3 warna inti plus 1 aksen.
- [ ] Tidak ada gradient ungu generik, glassmorphism berlebihan, glow di mana-mana, dan grid latar tanpa alasan.
- [ ] Struktur halaman mengikuti kebutuhan konten, bukan template. Bagian testimoni, statistik, dan FAQ hanya ada bila datanya nyata.
- [ ] Semua angka dan klaim punya sumber nyata, atau sudah dihapus.
- [ ] Setiap tombol dan tautan berfungsi dan mengarah ke tujuan yang ada.
- [ ] Tiga state tampil untuk setiap tampilan data: kosong, loading, error.
- [ ] Kontras teks memenuhi WCAG AA, keyboard bisa dipakai penuh, dan target ketuk minimal 44px.
- [ ] Layout mobile dicek: tidak ada overflow horizontal, teks tidak keluar dari wadah, navbar nyaman dipakai.
- [ ] Bila ada toggle tema, kedua mode berfungsi penuh.
- [ ] Hasil sudah dijalankan dan diklik satu per satu, bukan hanya dilihat di screenshot.
