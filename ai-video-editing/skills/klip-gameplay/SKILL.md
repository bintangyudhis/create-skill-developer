---
name: klip-gameplay
description: Edit klip gameplay FPS seperti Valorant menjadi video vertikal TikTok dengan FFmpeg. Memilih momen highlight dari rekaman panjang, potongan cepat, punch-in zoom ke crosshair, speed ramp dan slow motion di momen kill, sinkron beat musik, teks kill dan caption, reframe 16:9 ke 9:16, loudness -14 LUFS, dan setelan ekspor TikTok. Pakai setiap kali mengedit klip gameplay. Wajib lolos gerbang kualitas video sebelum dikirim.
---

# Klip Gameplay

Skill ini diadaptasi dari skill lokal Yudhis `edit-klip-valorant`, ditulis sendiri untuk Muse. Semua perintah memakai FFmpeg 8.1. Filter dan encoder yang dipakai di sini sama dengan yang teruji di TESTED.md repo ai-video-editing, tapi perintah klip gameplay yang panjang belum dijalankan ujung ke ujung sebagai satu perintah. Ganti nama berkas contoh dengan berkas nyata tiap pekerjaan.

## 1. Pilih momen highlight dari rekaman panjang

Jangan menonton rekaman mentah dari awal sampai akhir. Saring dulu calon momennya.

- Lonjakan suara, tembakan rapat atau bunyi kill, adalah penanda momen ramai. Cari bagian yang tidak senyap:

```bash
ffmpeg -i rekaman.mp4 -af silencedetect=noise=-28dB:d=0.3 -f null - 2>&1 | grep -E "silence_(start|end)"
```

Bagian di antara silence_end dan silence_start berikutnya adalah bagian bersuara. Momen kill biasanya ada di sana. Contoh nyata dari tes repo ini: deteksi menemukan jeda buatan detik 4 sampai 6 dengan tepat sampai milidetik.

- Perubahan adegan cepat juga penanda aksi:

```bash
ffmpeg -i rekaman.mp4 -vf "select='gt(scene,0.4)',showinfo" -f null - 2>&1 | grep showinfo | grep -o "pts_time:[0-9.]*"
```

- Ambil gambar contoh di sekitar tiap calon momen untuk memeriksa isinya secara visual sebelum memotong:

```bash
ffmpeg -ss 00:12:30 -i rekaman.mp4 -vf fps=1/2 -frames:v 10 kandidat-%02d.png
```

Pilih 1 sampai 3 momen terbaik per video. Klip TikTok yang kuat berisi satu momen utuh, bukan kumpulan potongan acak.

## 2. Potong dengan akurat

Potong dengan re-encode supaya titik potong tepat di frame yang dimaksud:

```bash
ffmpeg -ss 00:12:34.5 -i rekaman.mp4 -t 6.2 -c:v libx264 -crf 16 -preset medium -c:a aac potongan.mp4
```

Mulai potongan sedikit sebelum aksi, 0.3 sampai 0.8 detik, supaya penonton sempat membaca situasi, dan akhiri 0.5 sampai 1 detik sesudah kill terakhir.

## 3. Punch-in zoom ke crosshair

Crosshair ada di tengah layar. Zoom masuk ke tengah memberi tekanan di momen kill.

- Zoom tetap 150 persen untuk satu segmen pendek. Angka ini untuk sumber 1920x1080, crop 1280x720 di titik tengah, lalu kembali ke 1920x1080:

```bash
ffmpeg -i potongan.mp4 -vf "crop=1280:720:320:180,scale=1920:1080:flags=lanczos" zoom.mp4
```

- Zoom bergerak halus. Naikkan dulu resolusi 2 kali supaya zoompan tidak bergerigi, lalu zoom perlahan:

```bash
ffmpeg -i potongan.mp4 -vf "scale=3840:2160,zoompan=z='min(zoom+0.0012,1.45)':d=75:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1920x1080:fps=60" zoom-gerak.mp4
```

d adalah jumlah frame segmen itu. Pakai zoom hanya di 1 sampai 2 momen puncak per klip. Zoom di semua potongan membuat penonton pusing dan efeknya hilang.

## 4. Speed ramp dan slow motion di momen kill

Pola yang terbukti: kecepatan normal saat mendekat, lambat tepat di kill, normal lagi sesudahnya. Contoh membagi klip menjadi tiga segmen, 0 sampai 2 detik normal, 2 sampai 3 detik setengah kecepatan, 3 sampai 6 detik normal:

```bash
ffmpeg -i potongan.mp4 -filter_complex "[0:v]trim=0:2,setpts=PTS-STARTPTS[v0];[0:v]trim=2:3,setpts=2.0*(PTS-STARTPTS)[v1];[0:v]trim=3:6,setpts=PTS-STARTPTS[v2];[0:a]atrim=0:2,asetpts=PTS-STARTPTS[a0];[0:a]atrim=2:3,atempo=0.5,asetpts=PTS-STARTPTS[a1];[0:a]atrim=3:6,asetpts=PTS-STARTPTS[a2];[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]" -map "[v]" -map "[a]" ramp.mp4
```

Aturan: setpts 2.0 berarti setengah kecepatan, 0.5 berarti dua kali lebih cepat. atempo audio harus mengikuti faktor yang sama. atempo hanya menerima 0.5 sampai 100, jadi untuk 0.25 pakai dua atempo 0.5 berurutan. Untuk slow motion yang halus, rekaman sumber 60 fps jauh lebih baik daripada 30 fps.

## 5. Sinkron beat musik

- Ketahui BPM lagu. Interval satu ketukan adalah 60 dibagi BPM detik. Contoh: lagu 140 BPM berarti ketukan tiap 0.43 detik.
- Geser titik potong dan titik mulai slow motion ke ketukan terdekat, bukan ke angka bulat detik.
- Kill terakhir sebaiknya jatuh di drop atau ketukan paling keras. Cara yang paling bisa diandalkan di praktik: dengarkan dan catat cap waktu drop secara manual, lalu kunci semua potongan ke titik itu.

## 6. Teks kill dan caption

- Teks kill singkat dan besar, ACE atau HEADSHOT atau CLUTCH, muncul 0.1 sampai 1.1 detik saja. Contoh memakai DejaVu Sans Bold, font yang teruji ada di VM ini:

```bash
ffmpeg -i ramp.mp4 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='ACE':fontsize=90:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=120:enable='between(t,0.1,1.1)'" teks.mp4
```

Contoh nyata dari tes repo ini: perintah drawtext yang sama menghasilkan `teks.mp4` 293244 byte dan 10.0 detik.

- Caption percakapan memakai berkas ASS supaya gaya konsisten. Bakar ke video:

```bash
ffmpeg -i teks.mp4 -vf "ass=caption.ass" -c:a copy bercaption.mp4
```

Jaga teks minimal 150 piksel dari tepi bawah dan 120 piksel dari tepi kanan pada kanvas 1080x1920, karena di sana ada tombol dan caption bawaan TikTok.

## 7. Reframe 16:9 ke 9:16

Dua pilihan, putuskan dari isi klipnya:

- Crop tengah, untuk momen yang aksinya di tengah layar. Contoh sumber 1920x1080:

```bash
ffmpeg -i bercaption.mp4 -vf "crop=608:1080:656:0,scale=1080:1920:flags=lanczos" vertikal.mp4
```

Lebar crop adalah tinggi sumber kali 9 banding 16, dibulatkan ke angka genap, dan x adalah sisa lebar dibagi dua. Contoh nyata dari tes repo ini: sumber 1280x720 menjadi 1080x1920 dengan 378419 byte.

- Latar blur, untuk klip yang HUD dan ujung layarnya penting:

```bash
ffmpeg -i bercaption.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" vertikal.mp4
```

## 8. Loudness sekitar -14 LUFS

TikTok menormalkan audio ke sekitar -14 LUFS. Ukur dulu:

```bash
ffmpeg -i vertikal.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
```

Contoh nyata dari tes repo ini: pada sumber nada 440 Hz, hasil ukur integrated loudness output -14.05 LUFS dan true peak output -6.67. Lalu terapkan satu lintasan langsung bila waktu sempit:

```bash
ffmpeg -i vertikal.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11 -c:v copy final.mp4
```

Musik tidak boleh menenggelamkan suara game di momen kill. Turunkan musik 4 sampai 6 dB tepat di segmen kill bila perlu.

## 9. Ekspor TikTok

```bash
ffmpeg -i final.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -preset slow -c:a aac -b:a 320k -ar 48000 -movflags +faststart tiktok.mp4
```

Kanvas akhir wajib 1080x1920. Pertahankan fps sumber, 60 bila sumber 60. CRF 18 memberi kualitas tinggi dengan ukuran berkas yang masih wajar untuk unggah.

## 10. Gerbang terakhir

Sebelum berkas dikirim, jalankan skill `gerbang-kualitas-video`: ekstrak frame contoh, periksa secara visual, laporkan checklist apa adanya. Klip yang gagal gerbang tidak dikirim sebagai hasil jadi.
