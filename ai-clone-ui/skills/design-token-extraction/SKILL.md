---
name: design-token-extraction
description: "Ekstrak design token dari referensi dan bangun design system. Ambil warna, font, spacing, radius, dan shadow dari CSS atau Figma, lalu tulis sebagai token tunggal yang dipakai semua komponen. Pakai saat referensi sudah ada dan komponen baru harus konsisten dengannya."
---

# Ekstraksi Design Token dan Design System

## Batas etika

Token diambil dari CSS milik sendiri, dari referensi berlisensi terbuka, atau dari Figma milik sendiri. Jangan mengekstrak token dari situs orang lain untuk meniru identitas mereknya. Warna khas merek dan font berbayar tidak boleh dipakai ulang. Lihat `SCOPE-AND-ETHICS.md` di repo ai-clone-ui.

## 1. Kumpulkan nilai mentah

Dari CSS, kumpulkan semua nilai literal: warna hex dan rgb, keluarga font, ukuran spasi, radius, dan shadow. Dari Figma, ekspor token dengan plugin Tokens Studio for Figma (MIT, 1635 stars, commit `a7bd457e86ed`).

## 2. Jalankan skrip ekstraksi repo ini

Skrip `examples/scripts/extract-tokens.py` memakai Python standar saja dan membaca variabel `:root` plus nilai literal:

```bash
python3 examples/scripts/extract-tokens.py examples/practice-site/styles.css examples/tokens/
```

Hasil nyata di VM ini dari `examples/practice-site/styles.css`:

- 7 token warna: bg `#faf6f0`, surface `#ffffff`, text `#221a14`, muted `#6f6259`, primary `#8a4b23`, primary-hover `#6f3a1a`, border `#e3d9cd`
- 5 token spacing: 4, 8, 16, 24, 48 piksel
- 2 token font: body system-ui, heading Georgia
- 2 token radius: kartu 12px, tombol 999px
- 1 token shadow: `0 2px 12px rgb(34 26 20 / 0.08)`

Keluaran skrip adalah `tokens.json` dan `tokens.css`. Keduanya sudah ada di `examples/tokens/`.

## 3. Rapikan jadi skala

- Warna: satu warna primer, satu warna teks, satu warna redup, satu warna garis, latar dan permukaan. Buang warna yang hanya dipakai sekali, kecuali memang disengaja.
- Spasi: skala kelipatan, contoh 4, 8, 16, 24, 48. Jangan biarkan nilai acak seperti 13 atau 27 piksel.
- Radius: paling banyak tiga nilai, contoh kecil, kartu, dan pil.
- Font: paling banyak dua keluarga, satu untuk judul dan satu untuk isi. Font sistem diutamakan. Font unduhan hanya yang berlisensi terbuka.
- Shadow: paling banyak dua tingkat, kartu dan mengambang.

## 4. Tulis design system dari token

Satu berkas token jadi sumber tunggal. Komponen memakai token, bukan nilai mentah. Contoh struktur:

```text
tokens.json
tokens.css
components/button.css
components/card.css
```

Untuk lintas platform, Style Dictionary (Apache-2.0, 4935 stars, commit `795233d9bee6`) mengubah token jadi variabel CSS, Android, dan iOS dari satu sumber. Di VM ini Style Dictionary untested, lihat `TESTED.md`.

## 5. Periksa konsistensi

Cari nilai mentah di luar berkas token. Perintah cari warna hex di luar token:

```bash
grep -rho "#[0-9a-fA-F]\{6\}" --include="*.css" . | sort | uniq -c
```

Di situs latihan repo ini, 7 nilai hex unik semuanya tercatat sebagai token. Bila ada nilai mentah di komponen, pindahkan ke token atau beri alasan tertulis.

## Contoh input ke output nyata

Input: `examples/practice-site/styles.css` dengan 41 pemakaian `var(--...)` dan 7 nilai hex unik.

Output: `examples/tokens/tokens.json` dan `examples/tokens/tokens.css`. Isi `tokens.css` hasil generate:

```css
:root {
  --color-bg: #faf6f0;
  --color-surface: #ffffff;
  --color-text: #221a14;
  --color-muted: #6f6259;
  --color-primary: #8a4b23;
  --color-primary-hover: #6f3a1a;
  --color-border: #e3d9cd;
  --font-body: system-ui, -apple-system, "Segoe UI", sans-serif;
  --font-heading: Georgia, "Times New Roman", serif;
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 16px;
  --space-4: 24px;
  --space-5: 48px;
  --radius-card: 12px;
  --radius-button: 999px;
}
```

## Yang tidak boleh dilakukan skill ini

- Menyalin token merek orang lain beserta namanya.
- Menambah token baru untuk tiap komponen kecil.
- Memakai font berbayar tanpa lisensi.
