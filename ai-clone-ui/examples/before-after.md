# Sebelum dan Sesudah

Angka nyata dari tes di VM ini pada 2026-12-13. Detail perintah lengkap ada di `TESTED.md`.

## Ekstraksi design token

- Sebelum: `examples/practice-site/styles.css` dengan 41 pemakaian `var(--...)` dan 7 nilai hex unik.
- Sesudah: `examples/tokens/tokens.json` dan `examples/tokens/tokens.css`.
- Hasil: 7 token warna, 5 token spacing, 2 token font, 2 token radius, 1 token shadow.

## Perbandingan gambar dengan skrip PIL

Gambar uji 800x600, tiruan layout dengan header, hero, dan 3 kartu.

| Pasangan | Piksel berbeda | Persen selisih | Rata-rata selisih absolut |
|---|---|---|---|
| Identik lawan identik | 0 dari 480000 | 0.00 persen | 0.00 |
| Satu kartu berubah warna | 34821 dari 480000 | 7.25 persen | 12.50 |
| Dua frame testsrc berbeda | 60800 dari 480000 | 12.67 persen | 5.38 |

## Perbandingan gambar dengan pixelmatch

- Satu kartu berubah warna: 34821 piksel berbeda, 7.25 persen. Sama persis dengan skrip PIL.
- Identik lawan identik: 0 piksel berbeda. Sama persis dengan skrip PIL.

## PSNR dengan FFmpeg

- Dua frame testsrc berbeda: PSNR rata-rata 20.45 dB (r 19.86, g 22.41, b 19.60).
