# Hasil tes ai-design-assets

Tes dijalankan di VM ini pada 13 Desember 2026. Yang belum diuji diberi label `untested` dan alasannya ditulis jujur.

## Teruji

| Tes | Perintah atau cara | Hasil |
|---|---|---|
| Validasi SVG | `xml.etree.ElementTree.parse` pada 4 berkas SVG | 4 OK: `search-lucide.svg`, `home-tabler.svg`, `logo-kopi-pagi.svg`, `logo-kopi-pagi-mono.svg` |
| Validasi HTML | `html.parser` pada 2 berkas HTML | 2 OK: `contoh-ikon.html` 31 tag, `demo.html` 13 tag |
| Konversi gambar Pillow 10.2.0 | Gambar uji 1200x800 dibuat dengan Pillow, lalu disimpan sebagai PNG, WebP kualitas 80, dan JPEG kualitas 80 | PNG 29.994 byte, WebP 6.510 byte, turun 78 persen. JPEG 32.192 byte, lebih besar dari PNG pada gambar gradasi sintetis ini, jadi angka JPEG tidak dipakai sebagai klaim umum |
| Skrip pemeriksa aset | `python3 examples/aset-contoh/cek-aset.py examples` | 9 berkas, 0 peringatan, keluar dengan kode 0 |
| Aturan tulisan | grep em dash dan en dash pada semua berkas md, deteksi emoji dengan Python, grep pola secret | Tidak ada em dash, tidak ada en dash, tidak ada emoji, tidak ada secret |
| Pindai keamanan | `safe-anything --offline .` versi 1.2.1 | No problems found, 18 berkas dipindai, dependensi dilewati karena offline |
| Pindai anti-slop | `unslop-anything detect` pada 2 berkas HTML contoh | Nothing found di 2 berkas. Catatan alat: cek statis saja, bukan jaminan visual |
| Verifikasi sumber | API GitHub untuk 22 repo kandidat | 15 dipakai, 7 dibuang. Detail dan hash commit terpin ada di CURATION.md |

## Untested

| Item | Alasan |
|---|---|
| Perintah sharp dan SVGO di skill aset-web-cepat | `npm install` belum dijalankan di VM ini. Contoh kode ditulis dari dokumentasi resmi, bukan dari hasil jalan |
| Contoh kode Motion dan anime.js di skill motion-ui | Paket belum dipasang dan contoh belum dijalankan di browser |
| Demo HTML dibuka di browser sungguhan | Demo hanya divalidasi sebagai berkas. Tampilan visual belum diperiksa di browser |
| Generator gambar untuk contoh prompt | Tidak ada kunci API generator di VM ini. Contoh prompt berupa teks, tanpa gambar hasil |
| Pemasangan skill ke Claude Code dan Cursor | Perintah salin di `setup.md` belum dijalankan ujung ke ujung |
| MCP | Repo ini tidak menyertakan MCP. Tidak ada MCP desain aset open source yang lolos kurasi |

## Catatan

Angka konversi Pillow di atas memakai gambar gradasi sintetis, bukan foto nyata. Pada foto nyata, hasil WebP biasanya tetap jauh lebih kecil dari PNG, tapi persentase pastinya berbeda tiap gambar.
