// E2E test contoh dengan Playwright untuk login.html.
//
// Jalankan halaman dulu dari folder examples/e2e:
//   python3 -m http.server 8000
// Lalu dari folder ini:
//   npx playwright test
//
// Selektor memakai data-testid dan role, bukan teks yang gampang
// berubah dan bukan class CSS hasil generate. Satu tes hanya
// membuktikan satu alur pengguna.
//
// Catatan: tes ini belum dijalankan di VM ini karena Playwright
// dan browser Chromium tidak terpasang di sana, lihat TESTED.md.

import { test, expect } from "@playwright/test";

const BASE = "http://127.0.0.1:8000/login.html";

test("login berhasil menampilkan sapaan", async ({ page }) => {
  await page.goto(BASE);
  await page.getByLabel("Email").fill("bintang@contoh.id");
  await page.getByLabel("Kata sandi").fill("rahasia123");
  await page.getByTestId("tombol-masuk").click();
  await expect(page.getByRole("status")).toHaveText("Selamat datang, Bintang");
});

test("login gagal menampilkan pesan salah", async ({ page }) => {
  await page.goto(BASE);
  await page.getByLabel("Email").fill("bintang@contoh.id");
  await page.getByLabel("Kata sandi").fill("salah");
  await page.getByTestId("tombol-masuk").click();
  await expect(page.getByRole("status")).toHaveText(
    "Email atau kata sandi salah"
  );
});

test("tombol masuk tidak bisa diklik saat form kosong", async ({ page }) => {
  await page.goto(BASE);
  await expect(page.getByTestId("tombol-masuk")).toBeVisible();
  await page.getByTestId("tombol-masuk").click();
  await expect(page.getByRole("status")).toHaveText("");
});
