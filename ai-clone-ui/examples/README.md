# Contoh di Repo Ini

## Situs latihan

`practice-site/` adalah situs fiktif "Warung Kopi Pagi" yang dibuat sendiri untuk latihan kloning. Tidak ada merek, logo, atau aset milik pihak lain. Strukturnya: header dengan brand, nav, dan tombol, hero satu kolom, grid tiga kartu, bagian tentang, dan footer. Berkas `index.html` lolos parse dengan 40 elemen. Berkas `styles.css` memakai variabel 41 kali dan memuat 7 nilai hex unik.

Buka langsung di browser:

```bash
python3 -m http.server 8000 --directory examples/practice-site
```

Lalu buka `http://localhost:8000/` di browser.

## Token hasil ekstraksi

`tokens/` berisi `tokens.json` dan `tokens.css`, hasil nyata dari perintah:

```bash
python3 examples/scripts/extract-tokens.py examples/practice-site/styles.css examples/tokens/
```

Isinya: 7 token warna, 5 token spacing, 2 token font, 2 token radius, 1 token shadow.

## Skrip

`scripts/` berisi dua skrip Python standar:

- `extract-tokens.py`: baca CSS dan tulis `tokens.json` plus `tokens.css`. Butuh Python 3 saja.
- `compare-images.py`: bandingkan dua PNG dan tulis berkas diff. Butuh Pillow.

## Angka sebelum dan sesudah

`before-after.md` berisi angka nyata tiap operasi contoh. Hasil tes lengkap ada di `TESTED.md` di akar repo.
