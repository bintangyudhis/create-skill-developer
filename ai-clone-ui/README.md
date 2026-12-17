# ai-clone-ui

Skill mengkloning website dan UI untuk agen AI: screenshot jadi kode, URL jadi kode, ekstraksi design token, inspeksi browser lewat MCP, verifikasi visual, dan laporan hasil kloning. Semua contoh di repo ini memakai situs latihan milik sendiri, bukan situs orang lain.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

## Batas etika, baca dulu

Skill ini untuk belajar, referensi, dan desain milik sendiri. Dilarang menyalin aset berhak cipta (logo, gambar, font berbayar, teks merek), dilarang meniru branding untuk menipu pengguna, dan dilarang mengkloning situs untuk phishing atau penipuan. Hanya kloning situs latihan milik sendiri, desain contoh buatan sendiri, atau situs dengan lisensi terbuka. Aturan lengkap ada di `SCOPE-AND-ETHICS.md` dan diulang di tiap skill yang relevan. Bila ragu apakah sebuah referensi boleh dipakai, jangan dipakai.

## Mulai dalam 5 menit

1. Salin skill yang kamu butuhkan ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/screenshot-to-code ~/.claude/skills/
cp -r skills/design-token-extraction ~/.claude/skills/
cp -r skills/visual-verification ~/.claude/skills/
```

Untuk Cursor, salin ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

2. Buka situs latihan di repo ini dan ekstrak tokennya:

```bash
python3 examples/scripts/extract-tokens.py examples/practice-site/styles.css examples/tokens/
```

Hasil di VM ini: 7 token warna, 5 token spacing, 2 token font, 2 token radius, 1 token shadow. Lihat `examples/tokens/tokens.json`.

3. Bandingkan dua gambar dengan skrip contoh:

```bash
python3 examples/scripts/compare-images.py sebelum.png sesudah.png diff.png
```

Hasil di VM ini: gambar identik memberi 0.00 persen selisih, gambar dengan satu kartu berubah warna memberi 7.25 persen selisih. Lihat `examples/before-after.md` dan `TESTED.md`.

4. Sebelum memakai hasil kloning apa pun, jalankan skill `clone-report` dan isi `templates/clone-report.md` apa adanya.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/screenshot-to-code` | Screenshot jadi kode HTML, React, dan Tailwind |
| `skills/url-to-code` | URL jadi kode, inspeksi halaman sendiri atau berlisensi terbuka |
| `skills/design-token-extraction` | Ekstraksi design token dan pembuatan design system |
| `skills/mcp-browser-inspection` | Inspeksi browser lewat MCP Playwright dan Chrome DevTools |
| `skills/visual-verification` | Diff screenshot sebelum dan sesudah, banding layout secara objektif |
| `skills/clone-report` | Checklist perbandingan visual dan laporan hasil kloning |
| `mcp/` | Konfigurasi MCP terverifikasi: Playwright, Chrome DevTools, Puppeteer |
| `templates/visual-comparison-checklist.md` | Checklist perbandingan visual per halaman |
| `templates/clone-report.md` | Template laporan hasil kloning |
| `examples/practice-site/` | Situs latihan milik sendiri: HTML dan CSS dengan design token |
| `examples/tokens/` | Token hasil ekstraksi nyata dari situs latihan |
| `examples/scripts/` | Skrip `extract-tokens.py` dan `compare-images.py` |
| `examples/before-after.md` | Angka nyata sebelum dan sesudah tiap operasi contoh |
| `SCOPE-AND-ETHICS.md` | Batas etika dan ruang lingkup yang mengikat repo ini |
| `CURATION.md` | Skor tiap sumber: stars, lisensi, aktivitas, hasil baca kode |
| `TESTED.md` | Hasil tes yang benar-benar dijalankan di VM ini |

## Aturan yang mengikat repo ini

- Jangan salin buta. Sumber luar dirujuk lewat link dan commit hash terpin di `CURATION.md`.
- Jangan kloning situs orang lain tanpa izin atau lisensi terbuka. Situs latihan di repo ini adalah satu-satunya target contoh.
- Jangan sertakan logo, gambar, font berbayar, atau teks merek milik pihak lain di hasil kloning.
- Hasil kloning wajib diverifikasi visual sebelum dipakai. Lihat skill `visual-verification`.
- Laporan hasil kloning wajib jujur soal yang cocok dan yang belum cocok. Lihat skill `clone-report`.

## Lisensi

Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`. Sumber luar tetap memakai lisensi dan atribusi aslinya, lihat `CURATION.md`.
