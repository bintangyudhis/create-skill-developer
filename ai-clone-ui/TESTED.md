# Hasil Tes

Tes dijalankan di VM ini pada 2026-12-13 dengan Python 3.12.3, Pillow 10.2.0, FFmpeg 8.1.2, dan Node 24.22.1. Semua angka di bawah adalah hasil nyata, bukan perkiraan.

## Ekstraksi design token

Perintah:

```bash
python3 examples/scripts/extract-tokens.py examples/practice-site/styles.css examples/tokens/
```

Hasil: 7 token warna, 5 token spacing, 2 token font, 2 token radius, 1 token shadow. Literal hex di berkas: 7 nilai unik. Berkas `examples/tokens/tokens.json` dan `examples/tokens/tokens.css` terbentuk dari perintah ini.

Catatan: percobaan pertama salah mengklasifikasi token `shadow-card` sebagai warna karena nilainya mengandung `rgb()`. Perbaikan: cek nama `shadow` sebelum cek warna. Setelah perbaikan, `shadow-card` tercatat di kelompok shadow dan warna tinggal 7 token.

## Situs latihan

Perintah cek struktur:

```bash
python3 -c "from html.parser import HTMLParser ..."
```

Hasil: `examples/practice-site/index.html` lolos parse, 40 elemen total: 1 header, 1 nav, 3 section, 3 article kartu, 1 footer, 7 tautan, 10 paragraf. Berkas `styles.css` memakai variabel 41 kali dan memuat 7 nilai hex unik.

## Perbandingan gambar dengan skrip PIL

Gambar uji dibuat sendiri dengan Pillow, ukuran 800x600, tiruan layout sederhana: header, hero, dan 3 kartu.

Perintah:

```bash
python3 examples/scripts/compare-images.py /tmp/frame-sebelum.png /tmp/frame-sesudah-sama.png /tmp/diff-sama.png
python3 examples/scripts/compare-images.py /tmp/frame-sebelum.png /tmp/frame-sesudah-beda.png /tmp/diff-beda.png
```

Hasil gambar identik: 0 piksel berbeda, 0.00 persen selisih, rata-rata selisih absolut 0.00.

Hasil satu kartu berubah warna jadi cokelat: 34821 piksel berbeda dari 480000 total, 7.25 persen selisih, rata-rata selisih absolut per kanal 12.50. Berkas diff terbentuk di kedua kasus.

## Perbandingan gambar dengan pixelmatch

Perintah:

```bash
npm install pixelmatch pngjs
node run.mjs
```

Hasil: pixelmatch 8.0.0 memberi 34821 piksel berbeda, 7.25 persen, sama persis dengan skrip PIL di atas. Gambar identik memberi 0 piksel berbeda. Ini bukti dua alat independen sepakat pada angka yang sama.

## Perbandingan frame FFmpeg dengan PSNR

Perintah:

```bash
ffmpeg -f lavfi -i testsrc=duration=2:size=800x600:rate=30 -vf "select='eq(n,30)'" -frames:v 1 /tmp/ff-a.png
ffmpeg -f lavfi -i testsrc=duration=2:size=800x600:rate=30 -vf "select='eq(n,45)'" -frames:v 1 /tmp/ff-b.png
ffmpeg -i /tmp/ff-a.png -i /tmp/ff-b.png -filter_complex psnr -f null -
python3 examples/scripts/compare-images.py /tmp/ff-a.png /tmp/ff-b.png /tmp/ff-diff.png
```

Hasil PSNR: rata-rata 20.45 dB (r 19.86, g 22.41, b 19.60). Skrip PIL pada pasangan frame yang sama: 60800 piksel berbeda, 12.67 persen, rata-rata selisih absolut 5.38.

Catatan: percobaan pertama memakai frame nomor 60 dari video 2 detik 30 fps dan gagal karena frame hanya bernomor 0 sampai 59. Frame kedua diganti ke nomor 45 dan tes jalan.

## Versi MCP

Perintah:

```bash
npx --yes @playwright/mcp@latest --version
npx --yes chrome-devtools-mcp@latest --version
```

Hasil: Playwright MCP 0.0.87 dan Chrome DevTools MCP 1.16.0, keduanya mencetak nomor versi dan keluar dengan kode 0. Ini hanya membuktikan paket bisa diunduh dan dijalankan, bukan membuktikan inspeksi browser jalan.

## Tes yang belum dijalankan (untested)

- screenshot-to-code: butuh kunci API model (OpenAI atau sejenisnya). Tidak ada kunci di VM ini. Perintah dan alur di skill memakai sintaks dari README resmi, tapi belum dibuktikan jalan.
- Inspeksi browser nyata lewat Playwright MCP dan Chrome DevTools MCP: Chrome di VM ini terikat kebijakan VM dan tidak ada browser Playwright terpasang. Perintah `claude mcp add` untuk keduanya juga untested.
- Playwright dan Puppeteer ujung ke ujung (buka halaman, tangkap layar, baca DOM): tidak ada browser yang bisa dipakai di VM ini. Lightpanda terpasang tapi bukan browser visual dan tidak dipakai di tes ini.
- Style Dictionary, Tokens Studio, Storybook, Argos, shadcn/ui, dan daisyUI: belum dipasang atau dijalankan di VM ini. Perintah di skill memakai sintaks dari dokumentasi resmi tiap tool.
- Tangkapan layar situs latihan di browser nyata: belum dilakukan karena Chrome tidak bisa jalan di VM ini. Verifikasi visual di repo ini diuji pada gambar hasil generate, bukan pada screenshot browser.
- Perintah `npx puppeteer --version`: bukan perintah yang didukung Puppeteer, jadi tidak memberi hasil. Puppeteer sebagai pustaka tetap untested.
