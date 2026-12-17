---
name: mcp-browser-inspection
description: "Inspeksi halaman lewat MCP browser: Playwright dan Chrome DevTools. Buka URL, baca DOM dan CSS terhitung, tangkap layar, dan baca console. Pakai saat agen perlu melihat halaman yang sudah di-deploy atau memeriksa hasil kloning di browser. Hanya untuk halaman milik sendiri atau berlisensi terbuka."
---

# Inspeksi Browser lewat MCP

## Batas etika

Hanya inspeksi halaman milik sendiri atau halaman berlisensi terbuka. Jangan memakai MCP untuk melewati login, paywall, atau bot wall. Jangan mengunduh aset berhak cipta lewat browser. Lihat `SCOPE-AND-ETHICS.md` di repo ai-clone-ui.

## 1. Pilih server MCP

| Server | Dipakai untuk | Repo |
|---|---|---|
| Playwright MCP | Buka halaman, klik, isi form, tangkap layar | microsoft/playwright-mcp, Apache-2.0, 40947 stars |
| Chrome DevTools MCP | Baca console, network, performa, CSS terhitung | ChromeDevTools/chrome-devtools-mcp, Apache-2.0, 63477 stars |

Detail pasang ada di `mcp/playwright-mcp.md` dan `mcp/chrome-devtools-mcp.md`. Alternatif tanpa MCP: Puppeteer, lihat `mcp/puppeteer.md`.

## 2. Alur inspeksi standar

1. Buka URL target dan tunggu sampai jaringan tenang.
2. Tangkap layar di lebar 1280 dan 360 piksel, simpan keduanya.
3. Baca console dan catat error.
4. Baca struktur DOM: urutan section dan heading.
5. Baca CSS terhitung untuk elemen kunci: warna, font, spasi, radius.
6. Catat breakpoint: ubah lebar dan catat saat layout berubah.

## 3. Perintah contoh

Playwright MCP, lewat Claude Code:

```bash
claude mcp add playwright npx @playwright/mcp@latest
```

Chrome DevTools MCP, lewat Claude Code:

```bash
claude mcp add chrome-devtools npx chrome-devtools-mcp@latest
```

Contoh instruksi ke agen setelah MCP aktif:

```text
Buka URL pratinjau, tangkap layar beranda di lebar 1280 dan 360 piksel,
baca pesan error di console, dan laporkan yang rusak.
```

## 4. Catat hasil inspeksi

Tulis hasil dalam format tetap: URL, lebar layar, daftar error console, daftar elemen kunci dengan CSS terhitungnya, dan tautan ke berkas screenshot. Tanpa format tetap, hasil inspeksi sulit dibandingkan antar sesi.

## Contoh input ke output nyata

Input: perintah versi di VM ini.

```bash
npx --yes @playwright/mcp@latest --version
npx --yes chrome-devtools-mcp@latest --version
```

Output nyata: Playwright MCP 0.0.87 dan Chrome DevTools MCP 1.16.0, keduanya keluar dengan kode 0. Ini hanya membuktikan paket bisa diunduh dan dijalankan. Inspeksi browser nyata untested di VM ini karena Chrome terikat kebijakan VM dan tidak ada browser Playwright terpasang, lihat `TESTED.md`.

## Yang tidak boleh dilakukan skill ini

- Mengotomasi login akun orang lain atau akun pribadi tanpa pengawasan.
- Mengisi form pembayaran atau memakai kartu tanpa pengawasan manusia.
- Memakai MCP untuk mengambil data massal dari situs orang lain.
