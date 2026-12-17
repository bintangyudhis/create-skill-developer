#!/bin/bash
# Hapus bagian senyap dari video memakai silencedetect FFmpeg.
# Cara pakai: bash jumpcut.sh masuk.mp4 keluar.mp4
# Ambang default -30 dB, jeda minimum 0.5 detik, padding 0.1 detik.
# Logika silencedetect di skrip ini sama dengan perintah yang teruji di TESTED.md,
# tapi skrip ini sendiri belum dijalankan ujung ke ujung, lihat TESTED.md.
# Lisensi: MIT, karya repo ai-video-editing.
set -e
IN="$1"
OUT="$2"
THRESHOLD="${3:--30dB}"
DUR="${4:-0.5}"
PAD="${5:-0.1}"
if [ -z "$IN" ] || [ -z "$OUT" ]; then
  echo "Pakai: bash jumpcut.sh masuk.mp4 keluar.mp4 [ambang] [durasi-jeda] [padding]"
  exit 1
fi
ffmpeg -v info -i "$IN" -af "silencedetect=noise=$THRESHOLD:d=$DUR" -f null - 2> /tmp/jumpcut-detect.log
grep -E "silence_(start|end)" /tmp/jumpcut-detect.log
echo "Daftar jeda di atas. Potong manual tiap segmen bersuara dengan skill potong-otomatis,"
echo "atau gabungkan segmen bersuara dengan concat demuxer. Skrip ini berhenti di deteksi."
