# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 2026-12-13. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan. Pengecualian dicatat apa adanya di bawah.

## Tabel skor tool

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| FFmpeg/FFmpeg | 69299 | LGPL-2.1 atau GPL, lihat catatan | Push terakhir 12 Des 2026 | `e31778ac9ca1` (12 Des 2026) | Dokumentasi lengkap di ffmpeg.org dan README repo | Tool C besar untuk encode dan filter video dan audio. Diuji nyata di VM ini, lihat TESTED.md. Tidak ada kode mencurigakan pada daftar file dan README. |
| openai/whisper | 114596 | MIT | Push terakhir 31 Agu 2026 | `86098128c0b4` (31 Agu 2026) | README lengkap, model dan opsi dijelaskan | Transkripsi ucapan ke teks, Python dan PyTorch. Diuji nyata di VM ini, lihat TESTED.md. Tidak ada kode mencurigakan pada daftar file dan README. |
| SYSTRAN/faster-whisper | 27457 | MIT | Push terakhir 25 Nov 2026 | `6cb639e70786` (12 Nov 2026) | README lengkap, contoh pemakaian jelas | Implementasi Whisper berbasis CTranslate2, lebih cepat dan hemat RAM. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| ggml-org/whisper.cpp | 56111 | MIT | Push terakhir 11 Des 2026 | `c331e9ca30b5` (11 Des 2026) | README lengkap | Port Whisper ke C dan C++, tanpa dependensi berat. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| remotion-dev/remotion | 79123 | Lisensi Remotion, bukan lisensi OSI, lihat catatan | Push terakhir 12 Des 2026 | `45d2b69d3123` (12 Des 2026) | Dokumentasi lengkap di remotion.dev | Framework video berbasis React. Render butuh Chromium, tidak bisa di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| Breakthrough/PySceneDetect | 5816 | BSD-3-Clause | Push terakhir 5 Des 2026 | `30337dd07c3a` (5 Des 2026) | README dan docs lengkap | Deteksi perubahan adegan dan pemotong video, Python dan OpenCV. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| wyattblue/auto-editor | 6406 | Unlicense | Push terakhir 8 Des 2026 | `9974393021e0` (8 Des 2026) | README lengkap | Potong otomatis berbasis analisis audio dan gerak. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| Zulko/moviepy | 15306 | MIT | Push terakhir 26 Agu 2026 | `211e4b15f6ce` (26 Agu 2026) | README dan docs lengkap | Edit video lewat Python di atas FFmpeg. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |

## Tabel skor skill referensi

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Catatan |
|---|---|---|---|---|---|
| 6missedcalls/video-editing-skill | 59 | MIT | Push terakhir 27 Feb 2026 | `7dc6e1da66f4` (27 Feb 2026) | Skill Claude Code untuk edit video FFmpeg dan Whisper. Repo kecil tapi aktif dan lisensi jelas. Isinya diadaptasi ke skill `ffmpeg-dasar` dan `subtitle-transkripsi` di repo ini, bukan disalin mentah. |
| haidrrrry/claude-remotion-skill | 1774 | MIT | Push terakhir 8 Des 2026 | `f76b998b8835` (8 Des 2026) | Skill motion graphics Remotion. Diadaptasi ke skill `motion-graphics-remotion` di repo ini, dengan catatan jujur bahwa Remotion tidak bisa render di VM ini. |

## Sumber lokal Yudhis yang diadaptasi

Isi di bawah ini bukan repo luar. Skill lokal Yudhis di `~/workspace/custom-skills/` ditulis sendiri atau disalin dengan izin dan atribusi di berkas aslinya. Repo ini mengadaptasi isinya, bukan menyalin mentah, dengan atribusi dikurasi Yudhis (bintangyudhis).

| Sumber lokal | Dipakai di skill | Catatan |
|---|---|---|
| `video-editing/SKILL.md` | `ffmpeg-dasar`, `subtitle-transkripsi` | Berasal dari 6missedcalls/video-editing-skill, MIT, disalin atas izin Yudhis 26 Nov 2026. Perintah contoh di repo ini diuji ulang dengan FFmpeg 8.1. |
| `edit-klip-valorant/SKILL.md` | `klip-gameplay` | Ditulis sendiri untuk Muse. Semua perintah memakai FFmpeg 8.1. Diadaptasi dengan contoh angka yang teruji di TESTED.md. |
| `gerbang_video_anti_slop/SKILL.md` | `gerbang-kualitas-video` | Ditulis sendiri untuk Muse atas perintah Yudhis 26 Nov 2026. Checklist lulus atau gagal dipertahankan apa adanya. |
| `video-affiliate/SKILL.md` | `video-affiliate` | Ditulis sendiri untuk Muse. Aturan kejujuran klaim dipertahankan penuh, tidak boleh ditawar. |
| `remotion-motion-graphics/SKILL.md` | `motion-graphics-remotion` | Salinan haidrrrry/claude-remotion-skill, MIT, 1361 bintang per 26 Nov 2026. Catatan VM dipertahankan: Remotion tidak bisa render di VM ini, jalur render yang terbukti adalah FFmpeg. |

## Catatan lisensi

- FFmpeg: API GitHub mencatat lisensi `NOASSERTION`, karena repo memakai banyak berkas lisensi sekaligus. Lisensi aslinya diverifikasi dari berkas di repo: `COPYING.LGPLv2.1` ada di repo dan berukuran 26517 byte. FFmpeg dilisensikan LGPL 2.1 atau lebih baru, dan sebagian komponen opsional memakai GPL. Repo ini hanya memakai biner FFmpeg yang sudah terpasang, tidak menyalin kode FFmpeg, jadi tidak ada kewajiban copyleft yang dilanggar di sini.
- Remotion: API GitHub mencatat lisensi `NOASSERTION` dengan nama `Other`. Berkas `LICENSE.md` ada di repo dan berisi Lisensi Remotion, bukan lisensi open source OSI. Repo ini hanya merujuk Remotion sebagai framework dan tidak menyalin kodenya. Baca lisensi Remotion di repo aslinya sebelum memakai untuk proyek komersial.
- Unlicense pada wyattblue/auto-editor adalah pelepasan ke domain publik. Dipakai sebagai tool, bukan sebagai pustaka yang disalin.

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| `ggerganov/whisper.cpp` | Repo tidak ditemukan di API GitHub (404). Proyek pindah ke `ggml-org/whisper.cpp`, yang dipakai sebagai gantinya. |
| `c0dec0de/auto-editor` | Repo tidak ditemukan di API GitHub (404). Nama yang benar adalah `wyattblue/auto-editor`, yang dipakai sebagai gantinya. |
| `kaegi/alass` | Lisensi GPL-3.0 tercatat, tapi push terakhir 28 Des 2023, lebih dari 12 bulan. Tidak dipakai. Sinkronisasi subtitle di repo ini memakai Whisper dengan cap waktu kata dan geser manual `-itsoffset` di FFmpeg. |

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Repo besar seperti FFmpeg dan Remotion tidak mungkin diaudit penuh di sini. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.

Atribusi: dikurasi Yudhis (bintangyudhis).
