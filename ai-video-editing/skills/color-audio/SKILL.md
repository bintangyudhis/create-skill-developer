---
name: color-audio
description: Koreksi warna dasar dan olah audio video. Koreksi exposure, white balance, saturasi dan kontras, normalisasi loudness ke -14 LUFS, denoise audio, dan atur volume. Pakai saat pengguna minta warna video diperbaiki, suara terlalu pelan atau keras, ada derau, atau audio tidak konsisten antar klip.
---

# Color dan Audio

Perbaiki tampilan dan suara video dengan filter FFmpeg. Urutannya: koreksi warna dulu, lalu audio. Satu seri video memakai setelan yang sama supaya feed terlihat satu keluarga.

## 1. Koreksi warna dasar

Naikkan kontras dan saturasi secukupnya, jangan berlebihan:

```bash
ffmpeg -i mentah.mp4 -vf "eq=contrast=1.06:saturation=1.12:brightness=0.01" -c:v libx264 -crf 18 -preset veryfast -c:a copy grade.mp4
```

Contoh nyata dari tes repo ini. Dari sumber 297227 byte, hasil `grade.mp4` 322777 byte dan 10.0 detik. Nilai eq di atas aman untuk sebagian besar rekaman. Bila video sudah terang, turunkan brightness ke 0. Bila warna sudah jenuh, turunkan saturation ke 1.05.

Periksa hasil grade di frame contoh sebelum memakai ke seluruh video:

```bash
ffmpeg -ss 5 -i grade.mp4 -frames:v 1 frame-cek.png
```

Untuk gameplay, grade tidak boleh mengubah warna tim atau indikator penting sampai sulit dibaca.

## 2. White balance dan exposure

Bila video kekuningan atau kebiruan, geser keseimbangan warna dengan colorbalance:

```bash
ffmpeg -i mentah.mp4 -vf "colorbalance=rs=-0.05:gs=0.0:bs=0.08" -c:v libx264 -crf 18 -preset veryfast -c:a copy wb.mp4
```

Nilai rs negatif mengurangi merah, bs positif menambah biru. Ubah 0.05 sekali jalan, lalu periksa frame. Perubahan besar sekaligus membuat warna tidak natural.

## 3. Normalisasi loudness ke -14 LUFS

Platform video pendek menormalkan audio ke sekitar -14 LUFS. Ukur dulu:

```bash
ffmpeg -i video.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
```

Contoh nyata dari tes repo ini. Pada sumber nada 440 Hz, hasil ukur: true peak input -14.46, integrated loudness output -14.05 LUFS, true peak output -6.67, tipe normalisasi dynamic, target offset 0.05.

Lalu terapkan dengan nilai hasil ukur untuk hasil yang akurat, atau satu lintasan langsung bila waktu sempit:

```bash
ffmpeg -i video.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11 -c:v copy final.mp4
```

Musik tidak boleh menenggelamkan suara bicara atau suara aksi utama. Turunkan musik 4 sampai 6 dB di bawah suara utama.

## 4. Denoise audio

Kurangi derau latar dengan afftdn. Nilai nf -25 cocok untuk derau ringan:

```bash
ffmpeg -i video.mp4 -af "afftdn=nf=-25" -c:v copy denoise.mp4
```

Contoh nyata dari tes repo ini. Dari sumber 297227 byte, hasil `denoise.mp4` 226011 byte dan 10.0 detik. Video disalin tanpa re-encode, hanya audio diproses. Nilai nf terlalu rendah membuat suara bicara terdengar seperti di bawah air. Bila suara mulai berubah, naikkan nf ke -20 atau -15.

Untuk derau dengung listrik, potong frekuensi rendah dengan highpass sebelum denoise:

```bash
ffmpeg -i video.mp4 -af "highpass=f=80,afftdn=nf=-25" -c:v copy denoise.mp4
```

## 5. Atur volume

Naikkan volume 6 dB:

```bash
ffmpeg -i video.mp4 -af "volume=6dB" -c:v copy keras.mp4
```

Turunkan volume musik di segmen tertentu saja, misalnya di antara detik 10 dan 20:

```bash
ffmpeg -i video.mp4 -af "volume=0.5:enable='between(t,10,20)'" -c:v copy musik-turun.mp4
```

Nilai volume 0.5 berarti setengah keras, sekitar turun 6 dB.

## 6. Samakan audio antar klip

Bila menggabung klip dari sumber berbeda, normalisasi tiap klip ke -14 LUFS dulu dengan loudnorm, baru gabung. Klip yang tidak dinormalisasi akan terdengar lompat keras pelan di titik sambung. Cek sambungan dengan mendengar 2 detik sebelum dan sesudah tiap titik gabung.
