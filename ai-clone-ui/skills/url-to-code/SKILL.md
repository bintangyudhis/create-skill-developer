---
name: url-to-code
description: "Ubah URL jadi kode dengan menginspeksi struktur halaman. Baca DOM, class, dan CSS halaman, lalu tulis ulang sebagai kode sendiri. Pakai saat pengguna memberi URL halaman miliknya sendiri atau halaman berlisensi terbuka dan minta dibuatkan kodenya. Jangan pakai untuk menyalin situs orang lain, aset berhak cipta, atau branding."
---

# URL jadi Kode

## Batas etika

Skill ini hanya dipakai untuk URL halaman milik sendiri atau halaman berlisensi terbuka. Jangan mengambil HTML, CSS, gambar, font, atau teks dari situs orang lain tanpa izin. Jangan memakai mode stealth atau bypass bot wall. Bila halaman dilindungi login atau bot wall, berhenti dan minta akses yang sah. Lihat `SCOPE-AND-ETHICS.md` di repo ai-clone-ui.

## 1. Pastikan izin dulu

Tulis di laporan: URL, pemilik halaman, dan dasar izin (milik sendiri atau lisensi terbuka beserta tautannya). Tanpa dasar izin, pekerjaan tidak dimulai.

## 2. Ambil struktur, bukan salinan mentah

Buka halaman dengan Playwright atau Chrome DevTools MCP, lihat `mcp-browser-inspection`. Simpan hal berikut:

- Struktur DOM: urutan section, heading, dan landmark.
- Class dan pola penamaan komponen.
- CSS terhitung untuk warna, font, spasi, radius, dan shadow.
- Breakpoint responsif: lebar saat layout berubah.

Jangan unduh gambar, font, atau aset lain dari halaman target. Aset diganti dengan placeholder atau aset buatan sendiri.

## 3. Ekstrak token dengan skrip

Jalankan ekstraksi token dari CSS yang terlihat. Untuk CSS milik sendiri, pakai skrip repo ini:

```bash
python3 examples/scripts/extract-tokens.py examples/practice-site/styles.css examples/tokens/
```

Hasil di VM ini: 7 token warna, 5 token spacing, 2 token font, 2 token radius, 1 token shadow. Untuk halaman dari browser, salin nilai CSS terhitung ke berkas token dengan format yang sama, lalu jalankan skill `design-token-extraction`.

## 4. Tulis ulang, jangan tempel

Tulis kode baru dari struktur dan token yang dicatat. Jangan menempel HTML atau CSS hasil inspeksi mentah ke proyek. Tujuannya meniru perilaku layout, bukan menyalin kode sumber. Bila struktur memakai pustaka komponen open source seperti shadcn/ui atau daisyUI, pakai pustaka itu sesuai lisensinya dan catat di laporan.

## 5. Ganti semua identitas

Nama merek, logo, teks khas, dan gambar diganti dengan identitas fiktif sebelum kode dipakai. Daftar penggantian ditulis di laporan kloning.

## 6. Verifikasi

Bandingkan hasil dengan halaman referensi memakai skill `visual-verification`. Isi `templates/visual-comparison-checklist.md` dan `templates/clone-report.md`.

## Alat

- Playwright (Apache-2.0, 102382 stars, commit `dcbcc870499b`): buka halaman, baca DOM, tangkap layar. Lihat `mcp/playwright-mcp.md`.
- Puppeteer (Apache-2.0, 95962 stars, commit `2d611a8c6ee5`): alternatif Playwright untuk Chrome. Lihat `mcp/puppeteer.md`.
- Chrome DevTools MCP (Apache-2.0, 63477 stars, commit `09ccf1c00bcb`): baca console, network, dan CSS terhitung. Lihat `mcp/chrome-devtools-mcp.md`.
- Tailwind CSS (MIT, 99148 stars, commit `4a74dde2ee97`): target penulisan ulang hasil kloning.

Semua alat di atas untested ujung ke ujung di VM ini karena tidak ada browser yang bisa dipakai, lihat `TESTED.md`.

## Contoh input ke output nyata

Input: URL situs latihan milik sendiri di repo ini, yaitu berkas `examples/practice-site/index.html` yang dibuka lewat server lokal.

Pembacaan: header flex dengan brand, nav, dan tombol. Hero satu kolom lebar 720 piksel. Grid tiga kartu. Footer dengan garis atas. Token tercatat di `examples/tokens/tokens.json`.

Output: token dan struktur yang sama ditulis ulang sebagai komponen. Contoh pemetaan ke Tailwind:

```html
<header class="flex items-center gap-6 px-6 py-4 bg-white border-b">
  <a class="text-xl font-bold" href="#">Warung Kopi Pagi</a>
  <nav class="ml-auto flex gap-4">
    <a href="#menu">Menu</a>
  </nav>
</header>
<section class="grid grid-cols-3 gap-4 max-w-5xl mx-auto px-4">
  <article class="bg-white border rounded-xl shadow p-6">
    <h2>Kopi Tubruk</h2>
    <p>Rp12.000</p>
  </article>
</section>
```

Nilai warna dan radius di contoh di atas mengikuti token di `examples/tokens/tokens.json`, bukan ditebak.

## Yang tidak boleh dilakukan skill ini

- Mengunduh dan memakai aset dari halaman target.
- Menempel HTML atau CSS target mentah.
- Mengabaikan login, paywall, atau bot wall dengan teknik bypass.
