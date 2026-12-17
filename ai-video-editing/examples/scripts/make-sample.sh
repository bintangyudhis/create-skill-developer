#!/bin/bash
# Buat video sampel uji dari lavfi, tanpa unduhan.
# Hasil: sampel.mp4 10 detik 1280x720 30 fps dengan nada 440 Hz,
# dan sampel-jeda.mp4 dengan pola yang sama tapi senyap di detik 4 sampai 6.
# Lisensi: MIT, karya repo ai-video-editing.
set -e
cd "$(dirname "$0")/../.."
ffmpeg -v error -f lavfi -i testsrc=duration=10:size=1280x720:rate=30 -f lavfi -i "sine=frequency=440:duration=10" -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 128k -shortest sampel.mp4 -y
ffmpeg -v error -f lavfi -i testsrc=duration=10:size=1280x720:rate=30 -f lavfi -i "aevalsrc=sin(2*PI*440*t)*(lt(t,4)+gt(t,6)):duration=10" -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 128k -shortest sampel-jeda.mp4 -y
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 sampel.mp4
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 sampel-jeda.mp4
