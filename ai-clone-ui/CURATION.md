# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 2026-12-13. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan. Pengecualian dicatat apa adanya di bawah.

## Tabel skor tool

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| abi/screenshot-to-code | 81763 | MIT | Push terakhir 15 Nov 2026 | `f2e5bbdd1dd5` (15 Nov 2026) | README lengkap, demo dan opsi model dijelaskan | Aplikasi screenshot jadi kode HTML, Tailwind, React, dan Vue. Butuh kunci API model. Belum diuji di VM ini karena tidak ada kunci. Tidak ada kode mencurigakan pada daftar file dan README. |
| microsoft/playwright-mcp | 40947 | Apache-2.0 | Push terakhir 11 Des 2026 | `0b105c561e98` (11 Des 2026) | README lengkap | Server MCP resmi Playwright untuk kendali browser. Perintah `--version` teruji jalan di VM ini (0.0.87). Tidak ada kode mencurigakan pada daftar file dan README. |
| ChromeDevTools/chrome-devtools-mcp | 63477 | Apache-2.0 | Push terakhir 11 Des 2026 | `09ccf1c00bcb` (11 Des 2026) | README lengkap | Server MCP resmi tim Chrome DevTools. Perintah `--version` teruji jalan di VM ini (1.16.0). Tidak ada kode mencurigakan pada daftar file dan README. |
| microsoft/playwright | 102382 | Apache-2.0 | Push terakhir 12 Des 2026 | `dcbcc870499b` (12 Des 2026) | Dokumentasi lengkap di playwright.dev | Framework otomasi browser Chromium, Firefox, dan WebKit. Dipakai untuk tangkap layar dan ekstraksi struktur halaman. Belum diuji ujung ke ujung di VM ini karena tidak ada browser Playwright terpasang. Tidak ada kode mencurigakan pada daftar file dan README. |
| puppeteer/puppeteer | 95962 | Apache-2.0 | Push terakhir 11 Des 2026 | `2d611a8c6ee5` (11 Des 2026) | Dokumentasi lengkap | API JavaScript untuk Chrome dan Firefox. Dipakai untuk tangkap layar dan inspeksi DOM. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| tailwindlabs/tailwindcss | 99148 | MIT | Push terakhir 9 Des 2026 | `4a74dde2ee97` (9 Des 2026) | Dokumentasi lengkap di tailwindcss.com | Framework CSS utility-first, target utama hasil kloning di repo ini. Nama lama `tailwindcss/tailwindcss` mengarah ke repo ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| shadcn-ui/ui | 130481 | MIT | Push terakhir 10 Des 2026 | `c666d3cf934d` (7 Des 2026) | Dokumentasi lengkap di ui.shadcn.com | Kumpulan komponen React yang disalin ke proyek sendiri, bukan dipasang sebagai paket. Dipakai sebagai referensi komponen hasil kloning. Tidak ada kode mencurigakan pada daftar file dan README. |
| saadeghi/daisyui | 43186 | MIT | Push terakhir 10 Des 2026 | `6b542047b900` (10 Des 2026) | Dokumentasi lengkap | Pustaka komponen Tailwind CSS. Dipakai sebagai referensi komponen hasil kloning. Nama `daisyui/daisyui` mengarah ke repo staging docs, nama benarnya `saadeghi/daisyui`. Tidak ada kode mencurigakan pada daftar file dan README. |
| style-dictionary/style-dictionary | 4935 | Apache-2.0 | Push terakhir 3 Nov 2026 | `795233d9bee6` (3 Nov 2026) | Dokumentasi lengkap | Build system untuk mengubah token desain jadi variabel lintas platform. Nama lama `amzn/style-dictionary` mengarah ke repo ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| tokens-studio/figma-plugin | 1635 | MIT | Push terakhir 11 Des 2026 | `a7bd457e86ed` (11 Des 2026) | README dan docs lengkap | Plugin Figma Tokens Studio untuk mengelola design token di Figma. Dipakai sebagai referensi format token. Tidak ada kode mencurigakan pada daftar file dan README. |
| mapbox/pixelmatch | 7048 | ISC | Push terakhir 24 Nov 2026 | `40558aa7a835` (24 Nov 2026) | README lengkap | Pustaka perbandingan gambar per piksel. Teruji nyata di VM ini: pixelmatch 8.0.0 memberi hasil sama dengan skrip PIL repo ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| storybookjs/storybook | 91936 | MIT | Push terakhir 12 Des 2026 | `c2f5739fdc8f` (12 Des 2026) | Dokumentasi lengkap | Workshop komponen UI: bangun, dokumentasi, dan tes komponen terpisah. Dipakai sebagai referensi pengujian visual komponen. Tidak ada kode mencurigakan pada daftar file dan README. |
| argos-ci/argos | 678 | MIT | Push terakhir 11 Des 2026 | `69273bb90087` (11 Des 2026) | README dan docs lengkap | Platform visual testing open source untuk tim dan agen AI. Repo kecil tapi aktif dan lisensi jelas. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| emilwallner/Screenshot-to-code | Push terakhir 16 Agu 2024, lebih dari 12 bulan. Lisensi tercatat NOASSERTION, tidak jelas. |
| lost-pixel/lost-pixel | Archived di GitHub. Tidak dipakai walau lisensi MIT. |
| niklasvh/html2canvas | Push terakhir 18 Jul 2024, lebih dari 12 bulan. |
| reg-viz/reg-suit | Push terakhir tercatat 9 Des 2026 tapi commit terbaru di branch master 16 Mar 2026, sekitar 9 bulan. Tidak bisa dipastikan aktif, jadi tidak dipakai. |
| browser-use/browser-use | Terverifikasi hidup (123304 stars, MIT, push 12 Des 2026, commit `b9e14693e63f`), tapi dipasarkan sebagai stealth yang menembus bot wall. Itu bertentangan dengan batas etika repo ini yang melarang bypass perlindungan situs. Dibuang karena alasan etika, bukan karena kualitas teknis. |

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Repo besar seperti Playwright dan Storybook tidak mungkin diaudit penuh di sini. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.

Atribusi: dikurasi Yudhis (bintangyudhis).
