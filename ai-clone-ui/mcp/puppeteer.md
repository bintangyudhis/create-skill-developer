# Puppeteer

Pustaka JavaScript untuk mengendalikan Chrome dan Firefox lewat API. Dipakai untuk tangkap layar, baca DOM, dan inspeksi halaman tanpa MCP.

## Sumber terverifikasi

- Repo: https://github.com/puppeteer/puppeteer
- Lisensi: Apache-2.0
- Stars: 95962 (dicek 2026-12-13)
- Commit terpin: `2d611a8c6ee5`
- Update terakhir: 2026-12-11

## Pasang

```bash
npm install puppeteer
```

Puppeteer mengunduh Chrome saat dipasang. Bila Chrome sudah ada, arahkan lewat variabel lingkungan `PUPPETEER_EXECUTABLE_PATH`.

## Contoh pakai

```js
import puppeteer from "puppeteer";

const browser = await puppeteer.launch();
const page = await browser.newPage();
await page.setViewport({ width: 1280, height: 800 });
await page.goto("http://localhost:8000/", { waitUntil: "networkidle0" });
await page.screenshot({ path: "sebelum.png" });
const warna = await page.evaluate(() => {
  const tombol = document.querySelector(".button-primary");
  return getComputedStyle(tombol).backgroundColor;
});
console.log(warna);
await browser.close();
```

Contoh di atas memakai URL server lokal milik sendiri. Ganti URL dengan halaman target yang sah.

## Status tes di VM ini

Untested. Puppeteer sebagai pustaka belum dijalankan di VM ini karena tidak ada Chrome yang bisa dipakai. Perintah `npx puppeteer --version` bukan perintah yang didukung, jadi tidak memberi hasil. Lihat `TESTED.md`.

## Batas

Hanya dipakai untuk halaman milik sendiri atau berlisensi terbuka. Jangan dipakai untuk melewati login, paywall, atau bot wall. Jangan mengunduh aset berhak cipta dari halaman target.
