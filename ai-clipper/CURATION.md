# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 2026-12-13. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan. Pengecualian dicatat apa adanya di bawah.

## Tabel skor tool clipper

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| Anil-matcha/AI-Youtube-Shorts-Generator | 6782 | MIT | Push terakhir 11 Des 2026 | `948a6bee0190` (11 Des 2026) | README lengkap, alternatif open source Opus Clip, Vidyo.ai, Klap, dan SubMagic | Alur penuh video panjang jadi Shorts 9:16, Python, main.py dan folder shorts_generator. Tidak ada kode mencurigakan pada daftar file dan README. |
| ColinGPT9/clips-studio | 865 | Apache-2.0 | Push terakhir 11 Des 2026 | `c2043707cbd9` (11 Des 2026) | README, ARCHITECTURE.md, CHANGELOG.md, KNOWN-ISSUES.md | Clipper dan editor lokal berbasis Concat dan HyperFrames, Docker tersedia. Tidak ada kode mencurigakan pada daftar file dan README. |
| artbyjazi/autoclip | 662 | MIT | Push terakhir 1 Agu 2026 | `5d0eac36fa61` (1 Agu 2026) | README, docs, CHANGELOG.md, SECURITY.md, tes di folder tests | Local-first, video panjang masuk dan klip 9:16 dengan caption dan speaker tracking keluar. Tidak ada kode mencurigakan pada daftar file dan README. |
| NaufalRizqullah/opensource-clipping | 635 | MIT | Push terakhir 11 Des 2026 | `2c2bcf919a74` (9 Des 2026) | README, docs, CHANGELOG.md, AGENTS.md, Docker Compose | Auto-clipper video panjang dan podcast dengan face tracking, folder clipping terpisah. Tidak ada kode mencurigakan pada daftar file dan README. |
| FFmpeg/FFmpeg | 69299 | LGPL-2.1 atau GPL, lihat catatan | Push terakhir 12 Des 2026 | `e31778ac9ca1` (12 Des 2026) | Dokumentasi lengkap di ffmpeg.org dan README repo | Tool C besar untuk encode dan filter video dan audio. Diuji nyata di VM ini, lihat TESTED.md. Tidak ada kode mencurigakan pada daftar file dan README. |
| openai/whisper | 114596 | MIT | Push terakhir 31 Agu 2026 | `86098128c0b4` (31 Agu 2026) | README lengkap, model dan opsi dijelaskan | Transkripsi ucapan ke teks, Python dan PyTorch. Diuji nyata di VM ini, lihat TESTED.md. Tidak ada kode mencurigakan pada daftar file dan README. |
| SYSTRAN/faster-whisper | 27457 | MIT | Push terakhir 25 Nov 2026 | `6cb639e70786` (12 Nov 2026) | README lengkap, contoh pemakaian jelas | Implementasi Whisper berbasis CTranslate2, lebih cepat dan hemat RAM. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| ggml-org/whisper.cpp | 56111 | MIT | Push terakhir 11 Des 2026 | `c331e9ca30b5` (11 Des 2026) | README lengkap | Port Whisper ke C dan C++, tanpa dependensi berat. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| Breakthrough/PySceneDetect | 5816 | BSD-3-Clause | Push terakhir 5 Des 2026 | `30337dd07c3a` (5 Des 2026) | README dan docs lengkap | Deteksi perubahan adegan dan pemotong video, Python dan OpenCV. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| wyattblue/auto-editor | 6406 | Unlicense | Push terakhir 8 Des 2026 | `9974393021e0` (8 Des 2026) | README lengkap | Potong otomatis berbasis analisis audio dan gerak. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| Zulko/moviepy | 15306 | MIT | Push terakhir 26 Agu 2026 | `211e4b15f6ce` (26 Agu 2026) | README dan docs lengkap | Edit video lewat Python di atas FFmpeg. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| yt-dlp/yt-dlp | 214937 | Unlicense | Push terakhir 12 Des 2026 | `232f3b1321b3` (12 Des 2026) | README dan wiki lengkap | Pengunduh audio dan video lewat CLI. Teruji versi 2026.12.06 dan ambil metadata di VM ini, lihat TESTED.md. Hanya untuk video milik sendiri atau berlisensi bebas. Tidak ada kode mencurigakan pada daftar file dan README. |
| libass/libass | 1222 | ISC | Push terakhir 12 Des 2026 | `2e1691164926` (12 Des 2026) | README lengkap | Renderer subtitle ASS dan SSA yang dipakai FFmpeg untuk bakar subtitle. Teruji lewat bakar ASS di VM ini, lihat TESTED.md. Tidak ada kode mencurigakan pada daftar file dan README. |
| tkarabela/pysubs2 | 462 | MIT | Push terakhir 10 Nov 2026 | `6371ae8bc2f9` (30 Okt 2026) | README lengkap | Pustaka Python untuk edit berkas subtitle. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| glenwrhodes/KillerSubtitles | 5 | MIT | Push terakhir 21 Juli 2026 | `45f8ef1ed891` (21 Juli 2026) | README lengkap, tes di folder tests | Generator subtitle gaya TikTok dari transkrip Whisper. Repo sangat kecil, 5 stars, jadi hanya referensi gaya, bukan dependensi utama. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |

## Tabel skor MCP

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| kajisho5/ffmpeg-skill | 16178 | MIT | Push terakhir 12 Des 2026 | `041d3f3a8ef9` (12 Des 2026) | README, AGENTS.md, CHANGELOG.md, plugin Claude, Cursor, dan Codex | 41 tool FFmpeg plus server MCP untuk agen coding. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| KyaniteLabs/kinocut | 307 | Apache-2.0 | Push terakhir 12 Des 2026 | `0f3ed26736f7` (12 Des 2026) | README, ARCHITECTURE.md, CHANGELOG.md, plugin Cursor | Server MCP edit video dengan guardrail, tool repurposing, klien Python. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| video-creator/ffmpeg-mcp | 159 | MIT | Push terakhir 20 Mei 2026 | `c2a9ab70fc82` (20 Mei 2026) | README lengkap | Server MCP pembungkus perintah FFmpeg lewat percakapan. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |

## Sumber lokal Yudhis yang diadaptasi

Isi di bawah ini bukan repo luar. Skill lokal Yudhis di `~/workspace/custom-skills/` ditulis sendiri untuk Muse. Repo ini mengadaptasi isinya, bukan menyalin mentah, dengan atribusi dikurasi Yudhis (bintangyudhis).

| Sumber lokal | Dipakai di skill | Catatan |
|---|---|---|
| `video-affiliate/SKILL.md` | `hook-judul` | Ditulis sendiri untuk Muse. Aturan kejujuran klaim dipertahankan penuh, tidak boleh ditawar. |
| `edit-klip-valorant/SKILL.md` | `reframe-vertikal`, `deteksi-momen` | Ditulis sendiri untuk Muse. Teknik crop, latar blur, zoom, dan deteksi jeda diadaptasi dengan angka yang teruji ulang di TESTED.md. |

## Catatan lisensi

- FFmpeg: API GitHub mencatat lisensi `NOASSERTION`, karena repo memakai banyak berkas lisensi sekaligus. Lisensi aslinya diverifikasi dari berkas di repo: `COPYING.LGPLv2.1` ada di repo dan berukuran 26517 byte. FFmpeg dilisensikan LGPL 2.1 atau lebih baru, dan sebagian komponen opsional memakai GPL. Repo ini hanya memakai biner FFmpeg yang sudah terpasang, tidak menyalin kode FFmpeg, jadi tidak ada kewajiban copyleft yang dilanggar di sini.
- Unlicense pada wyattblue/auto-editor dan yt-dlp/yt-dlp adalah pelepasan ke domain publik. Dipakai sebagai tool, bukan sebagai pustaka yang disalin.
- Remotion tidak dipakai di repo ini. Jalur render yang terbukti di VM ini adalah FFmpeg.

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| `aegisub/aegisub` | Push terakhir 1 Jan 2025, lebih dari 12 bulan. Head commit terakhir 2019. Tidak dipakai. Subtitle di repo ini memakai ASS dan libass lewat FFmpeg. |
| `eddieoz/reels-clips-automator` | Push terakhir 23 Sep 2023, lebih dari 12 bulan. Tidak dipakai. |
| `iknow4x/Android-Video-Trimmer` | Push terakhir 23 Okt 2024, lebih dari 12 bulan. Tidak dipakai. |
| `openclaw-easy/ViralMint` | Lisensi AGPL-3.0 dan repo masih muda, 227 stars. Tidak dipakai karena AGPL menuntut sumber hasil modifikasi dibuka bila dipakai sebagai layanan jaringan, dan repo ini tidak butuh editor lengkapnya. |
| `shotstack/shotstack-sdk-python` | Lisensi tidak tercatat di API dan hanya 27 stars. Tidak dipakai. |
| `alperensumeroglu/ai-clips-maker` | Lisensi `NOASSERTION` di API dan hanya 67 stars. Tidak dipakai. |

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Repo besar seperti FFmpeg tidak mungkin diaudit penuh di sini. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.

Atribusi: dikurasi Yudhis (bintangyudhis).
