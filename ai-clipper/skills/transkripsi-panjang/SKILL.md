---
name: transkripsi-panjang
description: Transkripsi video panjang jadi SRT ber-cap waktu dengan Whisper, faster-whisper, atau whisper.cpp, termasuk cara membagi video panjang dan memilih model. Pakai saat pengguna minta transkrip video panjang, teks dari video, atau SRT sebagai bahan potong klip.
---

# Transkripsi Video Panjang

Ubah video panjang jadi teks ber-cap waktu. Transkrip adalah bahan baku semua langkah clipper berikutnya: deteksi momen, potong, dan subtitle semuanya membaca SRT yang sama. Jalur utama adalah Whisper openai-whisper. Alternatif yang lebih cepat adalah faster-whisper, dan yang paling ringan adalah whisper.cpp. Semua sumber terverifikasi di CURATION.md.

## 1. Siapkan audio

Whisper mengharapkan WAV 16 kHz mono. Ekstrak dulu dari video:

```bash
ffmpeg -i video.mp4 -vn -ac 1 -ar 16000 audio16k.wav
```

Untuk video di atas satu jam, potong audio jadi bagian 30 menit supaya proses mudah dilanjutkan bila gagal di tengah:

```bash
ffmpeg -i audio16k.wav -f segment -segment_time 1800 -c copy bagian-%02d.wav
```

Transkripsi tiap bagian terpisah, lalu gabung SRT-nya dengan menggeser cap waktu bagian kedua dan seterusnya. Jangan transkripsi video mentah berjam-jam dalam satu perintah tanpa rencana lanjut bila gagal.

## 2. Pilih model

| Model | Ukuran | Cocok untuk |
|---|---|---|
| tiny | 72 MB | Draf cepat, cek alur, video pendek |
| base | 142 MB | Seimbang untuk video biasa, bawaan yang disarankan |
| small | 466 MB | Video berisik atau banyak istilah |
| medium | 1,5 GB | Transkrip final yang butuh akurasi tinggi |
| large | 2,9 GB | Arsip penting, butuh GPU dan waktu lama |

Model pertama yang dipakai mengunduh berkasnya. Di VM ini model `tiny` dan `base` sudah ada di cache (`~/.cache/whisper/`).

## 3. Transkripsi dengan Whisper

```bash
whisper audio16k.wav --model base --language id --output_format srt --output_dir hasil
```

Hasilnya berkas `hasil/audio16k.srt` dengan cap waktu per segmen. Untuk bahasa Inggris ganti `--language en`. Tanpa `--language`, Whisper menebak bahasanya sendiri. Bila `whisper` tidak ditemukan di PATH, pakai alamat lengkap `~/.local/bin/whisper` seperti di VM ini.

Hasil nyata dari tes repo ini: model `tiny` pada audio nada sine 440 Hz murni selama 30 detik memberi exit code 0 dan berkas SRT terbentuk, tapi isinya kosong, nol segmen, teks kosong. Audio itu tanpa ucapan, jadi hasil kosong itu wajar. Pelajarannya sama dengan repo ai-video-editing: jangan percaya transkrip tanpa memeriksa. Selalu baca hasil SRT sebelum dipakai ke langkah berikut.

## 4. Alternatif faster-whisper

Lebih cepat dan hemat RAM karena memakai CTranslate2, tanpa PyTorch. Perintahnya mirip, tapi lewat Python:

```bash
pip install faster-whisper
```

```python
from faster_whisper import WhisperModel
model = WhisperModel("base", device="cpu", compute_type="int8")
segments, info = model.transcribe("audio16k.wav", language="id")
for s in segments:
    print("[%.2f-%.2f] %s" % (s.start, s.end, s.text))
```

Perintah di atas memakai sintaks dari README resmi faster-whisper dan belum diuji di VM ini, lihat TESTED.md.

## 5. Alternatif whisper.cpp

Port Whisper ke C dan C++, tanpa dependensi berat, cocok untuk mesin lemah atau tanpa Python. Unduh biner release dari ggml-org/whisper.cpp, unduh model `ggml-base.bin`, lalu:

```bash
./whisper-cli -m ggml-base.bin -f audio16k.wav -l id --output-srt
```

Perintah di atas memakai sintaks dari README resmi whisper.cpp dan belum diuji di VM ini, lihat TESTED.md.

## 6. Periksa transkrip sebelum dipakai

- Baca SRT dari awal sampai akhir. Perbaiki nama, angka, dan istilah yang salah dengar.
- Cek segmen yang cap waktunya tumpang tindih atau durasinya di bawah 0,5 detik. Segmen seperti itu biasanya potongan ucapan yang salah.
- Bila satu segmen lebih dari 12 detik, pecah jadi dua di jeda alami supaya skor momen dan subtitle bekerja baik.
- Simpan SRT hasil periksa dengan nama yang jelas, misalnya `video-transkrip-bersih.srt`. SRT kotor jangan dipakai untuk potong otomatis.
