# Kurasi sumber ai-design-assets

Semua sumber dicek langsung lewat API GitHub pada 13 Desember 2026. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi terbuka, push terakhir kurang dari 12 bulan. Kode dibaca sekilas lewat struktur repo dan berkas lisensi, tidak ditemukan kode mencurigakan. Repo ini tidak menyalin kode dari sumber luar kecuali dua berkas ikon SVG di `examples/ikon-contoh`, yang dicantumkan sumbernya di dalam berkas.

Alasan repo ini layak dibangun: kebutuhan aset desain untuk agen coding nyata dan berulang, sumber open source yang besar dan aktif tersedia untuk ikon, font, motion, dan optimasi, dan tidak ada satu repo pun yang mengumpulkan kelimanya dalam bentuk skill siap pakai dengan contoh nyata.

## Sumber yang dipakai

| Sumber | Stars | Push terakhir | Lisensi | Commit terpin | Bukti dan catatan |
|---|---|---|---|---|---|
| lucide-icons/lucide | 26448 | 2026-12-12 | ISC | bc3f40176b3c | API melaporkan NOASSERTION, berkas LICENSE di repo jelas tertulis ISC. Commit terbaru 2026-12-11. Ikon `search.svg` asli dipakai di contoh. |
| tabler/tabler-icons | 23012 | 2026-12-10 | MIT | 39628b9e7bed | Commit terbaru 2026-12-10. Ikon `home.svg` asli dipakai di contoh. |
| tailwindlabs/heroicons | 23942 | 2026-05-12 | MIT | 616b7a4dbbf3 | Aktif, 6 issue terbuka. Cocok untuk UI Tailwind. |
| FortAwesome/Font-Awesome | 77077 | 2026-07-15 | Gratis, ikon CC BY 4.0, font OFL 1.1 | 14c65a3747d0 | Berkas LICENSE.txt dikonfirmasi: ikon CC BY 4.0, font SIL OFL 1.1. Versi gratis saja yang dipakai. |
| iconoir-icons/iconoir | 4738 | 2026-11-21 | MIT | 39834e3f193b | Set ikon kecil tapi aktif. |
| google/fonts | 20889 | 2026-12-12 | OFL 1.1 atau Apache 2.0 per font | 97b86ff6f36d | Repo tidak punya lisensi tingkat repo. Tiap font membawa lisensinya sendiri. Berkas OFL Inter dikonfirmasi di `ofl/inter/OFL.txt`. |
| fontsource/fontsource | 6329 | 2026-12-12 | MIT | d5da4647a238 | Font self-host untuk web. |
| simple-icons/simple-icons | 26356 | 2026-12-11 | CC0 1.0 | 7dad6e38d8e8 | Ikon merek. CC0 hanya soal hak cipta, merek dagang tetap milik pemiliknya. Hanya sebagai referensi. |
| pheralb/svgl | 6437 | 2026-12-06 | MIT | 69f2cee92685 | Logo merek SVG. Sama, hanya sebagai referensi, bukan untuk mengaku sebagai merek itu. |
| wordpress/openverse | 1099 | 2026-12-12 | MIT | be2807891209 | Pencari media berlisensi CC. Lisensi tiap media harus dicek satu per satu. |
| motiondivision/motion | 36329 | 2026-12-12 | MIT | e8b778f696cc | Penerus Framer Motion. Commit terbaru 2026-12-11. |
| juliangarnier/anime | 75679 | 2026-12-08 | MIT | bfe397900d3a | anime.js. Aktif. |
| lovell/sharp | 32917 | 2026-12-11 | Apache 2.0 | c9234b9b5c8a | Optimasi gambar Node.js. Aktif. |
| GoogleChromeLabs/squoosh | 26293 | 2026-12-06 | Apache 2.0 | e8d35e0fb66e | Catatan: push terakhir repo 2026-12-06, tapi commit terakhir di branch utama 2024-08-19. Hanya ditautkan sebagai alat web, bukan dependensi. |
| svg/svgo | 22872 | 2026-12-06 | MIT | 8b555c50e2e5 | Optimasi SVG. Aktif. |

## Sumber yang dibuang

| Sumber | Alasan dibuang |
|---|---|
| phosphor-icons/phosphor-icons | API mengembalikan Moved Permanently. Lokasi baru tidak terverifikasi, jadi dibuang. |
| remixicon/remixicon dan remixdesign/remixicon | Keduanya 404 di API GitHub. |
| rsms/inter | Push terakhir 2024-11-19, lebih dari 12 bulan. Inter tetap dipakai lewat google/fonts yang membawa berkas OFL-nya. |
| airbnb/lottie-web | Push terakhir 2025-09-01, lebih dari 12 bulan. Motion dan anime.js menutup kebutuhan animasi. |
| animate-css/animate.css | Push terakhir 2024-07-29 dan lisensi NOASSERTION di API. Dua alasan sekaligus. |
| imagemin/imagemin | Push terakhir 2025-03-07, lebih dari 12 bulan. Sharp dan SVGO menutup kebutuhan optimasi. |
| feathericons/feather | Push terakhir 2025-03-11, lebih dari 12 bulan. Lucide adalah penerusnya. |

## Cara pakai tabel ini

Pakai commit terpin di atas saat menautkan sumber di proyekmu, supaya contoh tetap sama walau repo sumber berubah. Bila sebuah sumber sudah tidak aktif saat kamu membaca ini, cek ulang lewat API GitHub sebelum memakai.
