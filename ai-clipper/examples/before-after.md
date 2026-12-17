# Sebelum dan Sesudah

Semua angka di bawah adalah hasil nyata dari tes di VM ini pada 2026-12-13, lihat TESTED.md. Video sumber dibuat sendiri dari lavfi, bukan unduhan. Perintah lengkap tiap operasi ada di TESTED.md dan di skill masing-masing.

## Video sumber

| Berkas | Durasi | Resolusi | Ukuran |
|---|---|---|---|
| `panjang.mp4` | 30.0 detik | 1280x720 | 872482 byte |

## Potong klip 15 detik dari tengah

| | Sebelum | Sesudah |
|---|---|---|
| Berkas | `panjang.mp4` | `klip.mp4` |
| Durasi | 30.0 detik | 15.0 detik |
| Resolusi | 1280x720 | 1280x720 |
| Ukuran | 872482 byte | 407366 byte |

Potongan memakai `-ss 5 -t 15`, jadi klip berisi detik 5 sampai 20 dari sumber.

## Reframe crop tengah ke vertikal

| | Sebelum | Sesudah |
|---|---|---|
| Berkas | `klip.mp4` | `klip-vertikal.mp4` |
| Durasi | 15.0 detik | 15.0 detik |
| Resolusi | 1280x720 | 1080x1920 |
| Ukuran | 407366 byte | 563897 byte |

Crop 405x720 di tengah, lalu scale ke 1080x1920. Ukuran naik karena resolusi naik.

## Reframe latar blur ke vertikal

| | Sebelum | Sesudah |
|---|---|---|
| Berkas | `klip.mp4` | `klip-blur.mp4` |
| Durasi | 15.0 detik | 15.0 detik |
| Resolusi | 1280x720 | 1080x1920 |
| Ukuran | 407366 byte | 1063046 byte |

Video utuh tampil di atas salinan buram dirinya. Ukuran hampir dua kali lipat crop tengah karena latar blur menyimpan detail di seluruh kanvas.

## Bakar subtitle kata per kata

| | Sebelum | Sesudah |
|---|---|---|
| Berkas | `klip-vertikal.mp4` | `klip-subtitle.mp4` |
| Durasi | 15.0 detik | 15.0 detik |
| Resolusi | 1080x1920 | 1080x1920 |
| Ukuran | 563897 byte | 829487 byte |

Subtitle dari `examples/contoh.ass`, dua baris dengan tag karaoke `\kf`. Decode penuh ke null lolos tanpa error.

## Teks hook di 3 detik pertama

| | Sebelum | Sesudah |
|---|---|---|
| Berkas | `klip-vertikal.mp4` | `klip-hook.mp4` |
| Durasi | 15.0 detik | 15.0 detik |
| Ukuran | 563897 byte | 590855 byte |

Teks "3 DETIK INI MENENTUKAN" tampil detik 0 sampai 3 dengan drawtext DejaVu Sans Bold 72.

## Ekspor TikTok dari klip bersubtitle

| | Sebelum | Sesudah |
|---|---|---|
| Berkas | `klip-subtitle.mp4` | `tiktok.mp4` |
| Durasi | 15.0 detik | 15.1 detik |
| Resolusi | 1080x1920 | 1080x1920 |
| Ukuran | 829487 byte | 1110572 byte |
| Audio | AAC 128k | AAC 128k, loudnorm -14 LUFS |

Durasi bertambah 0.1 detik karena loudnorm satu lintasan. Profil H.264 high, yuv420p, CRF 20, faststart aktif.

## Skor momen dari transkrip contoh

| Segmen | Cap waktu | Skor | Alasan |
|---|---|---|---|
| 2 | 5.0-9.0 | 8 poin | Pertanyaan, angka 90, emosi gagal, rasa ingin tahu kenapa |
| 4 | 15.0-19.0 | 3 poin | Emosi luar biasa, rasa ingin tahu coba |
| 3 | 10.0-14.0 | 1 poin | Rasa ingin tahu jawabannya |
| 5 | 20.0-24.0 | 1 poin | Rasa ingin tahu pertama dan kedua |
| 1 | 1.0-4.0 | 0 poin | Sapaan pembuka, bukan momen |

Segmen 2 adalah calon klip terbaik. Segmen 1 mendapat 0 poin dan tidak layak jadi klip.
