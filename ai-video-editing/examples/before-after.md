# Before dan After

Semua angka di bawah diukur nyata di VM ini pada 2026-12-13 dengan FFmpeg 8.1.2. Sumber: `sampel.mp4`, 10.0 detik, 1280x720, 30 fps, h264 dan aac, 297227 byte. Video dibuat dari lavfi lewat `examples/scripts/make-sample.sh`. Lihat `TESTED.md` untuk perintah lengkap tiap baris.

| Operasi | Sebelum | Sesudah | Keterangan |
|---|---|---|---|
| Potong detik 2 sampai 6 | 10.0 detik, 297227 byte | 4.0 detik, 100824 byte, 1280x720 | `potong.mp4`, re-encode CRF 18 |
| Gabung dua salinan | 10.0 detik, 297227 byte | 20.02 detik, 593205 byte, 1280x720 | `gabung.mp4`, concat demuxer, tanpa re-encode |
| Reframe vertikal | 1280x720, 297227 byte | 1080x1920, 378419 byte, 10.0 detik | `vertikal.mp4`, crop tengah lalu scale lanczos |
| Kompresi CRF 28 | 297227 byte | 224470 byte, 10.0 detik, 1280x720 | `kompres.mp4`, sekitar 24 persen lebih kecil |
| Konversi WebM VP9 | 297227 byte, mp4 | 387703 byte, 10.02 detik, webm | `sampel.webm`, libvpx-vp9 CRF 30, opus 96k |
| Kecepatan 1.25x | 10.0 detik, 297227 byte | 8.03 detik, 252294 byte | `cepat.mp4`, setpts 0.8 dan atempo 1.25 |
| Koreksi warna dasar | 297227 byte | 322777 byte, 10.0 detik | `grade.mp4`, eq kontras 1.06 dan saturasi 1.12 |
| Denoise audio afftdn | 297227 byte | 226011 byte, 10.0 detik | `denoise.mp4`, video disalin tanpa re-encode |
| Teks drawtext ACE | 297227 byte | 293244 byte, 10.0 detik | `teks.mp4`, DejaVu Sans Bold 90, tampil detik 0.1 sampai 1.1 |
| Bakar subtitle SRT | 297227 byte, tanpa subtitle | 328610 byte, 10.0 detik | `bercaption.mp4`, dua baris dari `contoh.srt`, decode penuh lolos |
| Deteksi jeda | Audio senyap detik 4 sampai 6 di `sampel-jeda.mp4` | Terdeteksi silence 4.0 sampai 6.000023, durasi 2.000023 detik | silencedetect noise -30 dB, durasi minimum 0.5 detik |
| Normalisasi loudness | True peak input -14.46 | Integrated loudness output -14.05 LUFS, true peak -6.67 | loudnorm target -14 LUFS, TP -1.0, LRA 11 |
| Deteksi adegan | Pola testsrc 10 detik | 2 perubahan adegan terdeteksi | select scene lebih dari 0.4 |
| Ekstrak frame | Video 10 detik | `frame-awal.png` 48018 byte, `lembar-kontak.png` 72345 byte | Frame detik 0.5 dan tile 4x4 dari fps 1/2 |
| Whisper model tiny | Audio 10 detik, nada sine 440 Hz | SRT 160 byte, 4 segmen berisi kata "Mereka" | Model tiny 72.1 MB terunduh, CLI jalan, tapi kata itu halusinasi pada audio non-ucapan |
