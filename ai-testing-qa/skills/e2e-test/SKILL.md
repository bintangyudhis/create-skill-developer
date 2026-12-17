---
name: e2e-test
description: "Menulis end to end test dengan Playwright atau Cypress: skenario dari sudut pengguna, selektor stabil, menunggu yang benar, dan membaca hasil serta trace saat gagal. Pakai saat pengguna minta tes alur login, checkout, form, atau halaman dari browser sungguhan."
---

# E2E Test

Sumber: `microsoft/playwright` (Apache-2.0, commit `dcbcc870499b`), `cypress-io/cypress` (MIT, commit `6445d7885778`), `microsoft/playwright-mcp` (Apache-2.0, commit `0b105c561e98`). Detail skor ada di `CURATION.md`.

## 1. Tes dari sudut pengguna, bukan dari sudut DOM

Skenario ditulis sebagai langkah pengguna: buka halaman, isi email, isi kata sandi, klik masuk, lihat sapaan. Jangan menulis langkah seperti klik elemen ke tiga di dalam div kedua. Contoh nyata dari repo ini, `examples/e2e/login.spec.js`:

```js
test("login berhasil menampilkan sapaan", async ({ page }) => {
  await page.goto(BASE);
  await page.getByLabel("Email").fill("bintang@contoh.id");
  await page.getByLabel("Kata sandi").fill("rahasia123");
  await page.getByTestId("tombol-masuk").click();
  await expect(page.getByRole("status")).toHaveText("Selamat datang, Bintang");
});
```

Halaman yang dites ada di `examples/e2e/login.html`, form login statis yang pesannya diubah JavaScript tanpa server.

## 2. Selektor stabil, dari yang paling tahan sampai yang paling rapuh

Urutan pilihan selektor:

1. `data-testid` untuk elemen yang tidak punya label, seperti tombol aksi.
2. Role dan label aksesibel, seperti `getByLabel` dan `getByRole`, karena mengikuti cara pengguna menemukan elemen.
3. Teks yang stabil, seperti judul halaman.
4. Jangan pakai class CSS hasil generate, struktur DOM, atau posisi ke n, karena ketiganya berubah saat desain diubah walau perilaku tetap sama.

## 3. Jangan pakai sleep, pakai auto waiting

Playwright menunggu elemen muncul, bisa diklik, dan stabil sebelum bertindak, dan `expect` dengan `toHaveText` mencoba lagi sampai batas waktu. Cypress punya retry bawaan yang sama pada assertion. `sleep` dengan angka tetap adalah sumber utama tes rapuh: terlalu pendek di mesin lambat, terlalu panjang di mesin cepat. Satu-satunya pengecualian adalah menunggu yang memang berbasis waktu, seperti animasi yang sengaja berdurasi tetap, dan itu pun lebih baik ditunggu lewat kondisi yang terlihat.

## 4. Satu tes satu alur, data disiapkan sebelum tes

Tiap tes mulai dari keadaan bersih: akun dibuat lewat API atau seed sebelum tes, bukan lewat klik di UI. Bila login dipakai di banyak tes, pakai state login yang disimpan sekali (Playwright `storageState`) dan bukan mengulang klik login di tiap tes. Tes login gagal dan tes login berhasil di repo ini berdiri sendiri dan tidak bergantung urutan jalan.

## 5. Membaca hasil saat gagal

Saat tes Playwright gagal, yang dibaca berurutan: pesan assertion (nilai yang diharapkan lawan nilai yang didapat), screenshot saat gagal, dan trace (`npx playwright show-trace`) untuk melihat tiap langkah dan DOM pada saat itu. Jangan menebak penyebab dari pesan saja. Bila gagal hanya kadang-kadang, jalankan tes itu 10 kali berurutan (`--repeat-each=10`) sebelum menyimpulkan penyebabnya.

## 6. Playwright lawan Cypress

Playwright memakai banyak browser (Chromium, Firefox, WebKit) dalam satu API, jalan di banyak bahasa, dan cocok untuk aplikasi yang butuh banyak tab atau konteks. Cypress jalan di dalam browser yang sama dengan aplikasi, memberi pengalaman debug yang cepat lewat time travel, dan cocok untuk tim yang fokus pada satu aplikasi web. Pilih satu, jangan pakai dua-duanya untuk aplikasi yang sama.

## 7. Menjalankan tes

Dari folder `examples/e2e`, jalankan halaman dulu:

```bash
python3 -m http.server 8000
```

Lalu dari terminal lain:

```bash
npx playwright test
```

Catatan: tes ini belum dijalankan di VM ini karena Playwright dan Chromium tidak terpasang di sana, lihat `TESTED.md`. Bila kamu memasang Playwright pertama kali, jalankan `npx playwright install` untuk mengunduh browsernya.

## 8. Tanda e2e test yang buruk

- Selektor memakai class hasil generate atau posisi DOM.
- Tes memakai `sleep` dengan angka tetap.
- Tes bergantung pada urutan jalan atau data sisa dari tes sebelumnya.
- Satu tes mengklik 20 langkah dan memeriksa 10 hal sekaligus.
- Tes menguji logika bisnis lewat UI padahal unit test lebih cepat dan lebih tepat untuk itu.
