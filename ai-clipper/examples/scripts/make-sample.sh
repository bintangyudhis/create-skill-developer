#!/usr/bin/env bash
# Buat video sampel 30 detik 1280x720 untuk tes clipper.
# Video buatan sendiri dari lavfi, bukan unduhan.
# Hasil di VM ini: panjang.mp4 872482 byte, durasi 30.0 detik.
set -e
ffmpeg -y -v error -f lavfi -i testsrc=duration=30:size=1280x720:rate=30 \
  -f lavfi -i "sine=frequency=440:duration=30" \
  -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 128k -shortest panjang.mp4
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 panjang.mp4
