---
name: motion-graphics-remotion
description: Membuat dan mengedit motion graphics dengan Remotion, video berbasis React. Pakai setiap kali pengguna minta video motion graphics, intro atau outro, animasi logo, Reel atau Short atau video promo, animasi teks, atau menyebut Remotion. Selalu baca skill ini sebelum menulis kode Remotion. Perhatian: Remotion tidak bisa render di VM ini, render dilakukan di laptop atau VPS.
---

# Motion Graphics Remotion

Remotion me-render komponen React frame demi frame menjadi video. Kualitas kode bukan hambatan utama, tapi craft desain gerak. Skill ini diadaptasi dari haidrrrry/claude-remotion-skill, MIT, 1774 bintang per 13 Des 2026, dan dari skill lokal Yudhis `remotion-motion-graphics`.

## Fakta lingkungan yang mengikat

- Remotion tidak bisa render di VM ini. Chrome di sini terikat kebijakan VM dan mati saat dijalankan langsung, dan unduhan Chromium standar gagal.
- Karena itu di VM ini skill ini dipakai untuk menulis proyek Remotion yang lengkap dan benar, lalu render dilakukan di laptop Yudhis atau VPS.
- Jalur render yang terbukti jalan di VM ini adalah FFmpeg 8.1, lihat skill `ffmpeg-dasar` dan `klip-gameplay`.
- Setiap video yang dikirim ke Yudhis wajib melewati skill `gerbang-kualitas-video` dulu.

## Aturan yang tidak bisa ditawar, berlaku untuk tiap komposisi

1. Jangan pernah memakai interpolasi linear. Tiap `interpolate()` memakai kurva easing, tiap entrance memakai `spring()`. Selalu pakai `extrapolateLeft` dan `extrapolateRight` dengan nilai `clamp`.
2. Entrance menganimasikan 2 sampai 3 properti sekaligus, opacity tambah translateY tambah scale. Fade sendirian dilarang.
3. Semua elemen masuk berjenjang, offset 3 sampai 6 frame antar elemen. Tidak ada yang masuk serentak.
4. Exit ada dan lebih cepat dari entrance, sekitar 10 frame lawan 20 frame.
5. Lima lapis di tiap scene, dari bawah ke atas: background mesh, aset, grafik dan teks, color grade, lalu grain dan vignette. Jangan pernah memakai latar datar polos.
6. Tiap gambar diam memakai Ken Burns, scale pelan 1 ke 1.08 tambah pan. Tiap aset video memakai `<OffthreadVideo>`, bukan `<Video>`.
7. Elemen yang diam lebih dari 2 detik diberi micro-motion gelombang sinus supaya bernapas.
8. Semua timing diturunkan dari `fps` lewat `useVideoConfig()`. Jangan memakai angka frame ajaib.
9. Satu objek tema di atas proyek, warna, easing, preset spring, dan font. Jangan menulis warna hex atau easing langsung di komponen.
10. Render, ekstrak frame, LIHAT frame itu, perbaiki, render ulang. Jangan pernah mengirim render yang belum diverifikasi.

## Alur kerja

### Langkah 1, scope

Tentukan durasi, fps, 30 bawaan dan 60 hanya untuk gerak cepat yang berat, dimensi, 1080x1920 untuk Reels dan Shorts dan 1920x1080 untuk landscape, aset yang ada, dan apakah ini komposisi baru atau edit proyek lama. Bila mengedit proyek lama, baca `src/` sampai habis dulu, cari tema atau buat, dan perbaiki pelanggaran aturan di atas sebelum menambah fitur.

### Langkah 2, setup

Proyek baru:

```bash
npm install remotion @remotion/cli react react-dom
```

Struktur: `src/index.ts` untuk registerRoot, `src/Root.tsx` untuk Composition dan durasi dan fps dan ukuran, `src/scenes/` untuk scene, `src/components/` untuk komponen. Aset pengguna di `public/`, dimuat lewat `staticFile()`.

### Langkah 3, bangun

Ritme scene: HIT, tahan 15 sampai 20 frame, bangun, HIT. Sesuatu harus bergerak dalam 15 frame pertama. Jangan lebih dari 90 frame tanpa elemen visual baru.

### Langkah 4, render di laptop atau VPS

```bash
npx remotion render src/index.ts <CompId> out/video.mp4 --codec h264 --crf 17
```

Remotion butuh biner Chromium. Bila unduhan otomatis gagal, cari biner yang ada dan teruskan secara eksplisit:

```bash
which chromium chromium-browser google-chrome 2>/dev/null
npx remotion render ... --browser-executable=<path>
```

Jangan mencoba perintah ini di VM ini seolah bisa jalan. Chrome di VM ini mati karena kebijakan VM.

### Langkah 5, verifikasi, wajib dan tidak boleh dilewat

Ekstrak frame di momen kunci dan periksa tiap frame secara visual:

```bash
for f in 15 45 90 150; do
  npx remotion still src/index.ts <CompId> out/check_$f.png --frame $f --overwrite
done
```

Bila FFmpeg tersedia, ekstrak dari mp4 jadi juga memverifikasi encode-nya:

```bash
ffmpeg -v error -ss 1.5 -i out/video.mp4 -frames:v 1 check_1.png
```

Yang dicari dan diperbaiki, urut dari yang paling sering terjadi:

- Bug spasi: `gap` dan `margin` dalam `em` dihitung dari font-size parent, sering 16px, bukan dari ukuran teks. Pakai nilai px di flex container sekitar teks besar.
- Teks meluber atau menyentuh tepi frame. Jaga konten penting di 75 persen tengah secara vertikal untuk 9:16, karena UI platform menutup atas dan bawah.
- Elemen terlihat sebelum entrance atau sesudah exit karena clamp hilang.
- Warna dan kontras gagal: warna hero di lebih dari satu elemen per frame, teks redup tidak terbaca di atas grade.
- Urutan lapis salah: grain dan vignette harus di atas, grade di atas konten.

Perbaiki, render ulang, ekstrak ulang, periksa ulang. Kirim hanya setelah satu putaran bersih.

### Mengedit footage yang sudah ada

Untuk menambah caption, grade, atau intro dan outro ke mp4 yang sudah ada, bukan membangun dari nol: taruh berkas di `public/`, render sebagai lapis aset dengan `<OffthreadVideo src={staticFile("clip.mp4")} />`, atur durasi komposisi dari panjang klip, dan tumpuk grafik, grade, dan grain di atasnya. Ketahui durasi dan fps klip dengan `ffprobe` sebelum mengatur komposisi. Untuk caption yang sinkron kata demi kata di atas ucapan, transkripsi dulu dengan Whisper, lihat skill `subtitle-transkripsi`.

## Kegagalan umum yang harus dihindari

- Emoji sebagai ikon. Emoji me-render sebagai glyph warna platform yang mengabaikan palet dan merusak aturan satu warna hero.
- Tidak ada aset SFX bukan alasan mengirim video bisu. Sintesis kit minimal sebagai WAV 16-bit dari skrip Node, whoosh dari noise-burst, pop dari pitch-drop, kick dari sine-thump, pad dari detuned-sine, ke `public/sfx/`.
- Satu komponen raksasa sebagai ganti potongan kecil bertema yang bisa dipakai ulang.
- `durationInFrames` tidak cocok antara Composition dan isi scene, sehingga ada udara mati.
- Lupa `--overwrite` saat render ulang, lalu memeriksa berkas lama.
- Font: jangan mengandalkan font bawaan sistem untuk teks hero. Muat display font lewat `@remotion/google-fonts` atau `@font-face` tambah `staticFile`.
- Mendeskripsikan hasil ke pengguna sebagai ganti me-render dan memverifikasi.
