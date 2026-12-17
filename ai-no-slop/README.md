# ai-no-slop

Aturan global kualitas output AI: tulisan, desain, kode, dan riset yang bebas dari pola generik hasil generate. Repo ini berisi enam skill siap pakai untuk agen coding, satu checklist review, dan tiga contoh review nyata. Repo ini juga contoh hidup dari aturannya sendiri. Setiap dokumen di sini ditulis mengikuti aturan yang sama.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

## Mulai dalam 5 menit

1. Pilih skill yang kamu butuhkan. Daftar lengkap ada di bawah.
2. Salin folder skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/tulis-anti-slop ~/.claude/skills/
cp -r skills/desain-anti-slop ~/.claude/skills/
cp -r skills/kode-anti-slop ~/.claude/skills/
cp -r skills/riset-anti-slop ~/.claude/skills/
```

Untuk Cursor, salin ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

3. Uji aturan tulisan pada contoh buruk yang disertakan:

```bash
python3 examples/scripts/check-tulisan.py examples/contoh-buruk.txt
```

Hasil yang benar: skrip melaporkan temuan dan keluar dengan kode bukan nol. Lalu uji contoh baiknya:

```bash
python3 examples/scripts/check-tulisan.py examples/contoh-baik.txt
```

Hasil yang benar: skrip melaporkan nol temuan dan keluar dengan kode nol. Angka hasil tes ada di `TESTED.md`.

4. Sebelum mengirim output AI apa pun, jalankan `templates/review-checklist.md` pada output itu. Tiga contoh review nyata ada di `examples/review-teks.md`, `examples/review-desain.md`, dan `examples/review-kode.md`.

5. Bila outputmu memakai klaim atau angka, ikuti skill `riset-anti-slop`: setiap klaim punya sumber dan cara verifikasi.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/tulis-anti-slop` | Tulisan langsung dan spesifik, tanpa pembuka klise, tanpa kata hiasan, tanpa daftar yang tidak perlu |
| `skills/desain-anti-slop` | Desain dengan arah estetika yang jelas, tanpa gradient ungu generik, tanpa kartu seragam |
| `skills/kode-anti-slop` | Kode tanpa komentar berlebihan, tanpa abstraksi yang tidak perlu, tanpa fungsi atau dependensi fiktif, wajib jalan dan dites |
| `skills/riset-anti-slop` | Riset tanpa fakta atau URL karangan, setiap klaim ada sumber dan cara verifikasi |
| `skills/laporan-anti-slop` | Laporan berbasis bukti, angka terverifikasi, bedakan selesai, berjalan, dan gagal |
| `skills/prompt-gambar-anti-slop` | Prompt gambar konkret dengan daftar larangan, periksa hasil sebelum dipakai |
| `templates/review-checklist.md` | Checklist review untuk memeriksa output AI apa pun |
| `examples/` | Tiga contoh review nyata (teks, desain, kode), contoh buruk dan baik, dan skrip pemeriksa tulisan |

## Aturan tulisan repo ini

Semua dokumen di repo ini mengikuti aturan yang sama, tanpa kecuali:

- Tanpa karakter em dash (U+2014) dan tanpa karakter en dash (U+2013). Pakai koma, titik, titik dua, atau tanda kurung.
- Titik koma seminimal mungkin.
- Tanpa emoji.
- Bahasa lugas, tanpa kata marketing hasil generate.
- Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

Skrip `examples/scripts/check-tulisan.py` memeriksa aturan ini secara otomatis. Bila ada satu dokumen di repo ini yang melanggar aturan di atas, itu kegagalan. Laporkan sebagai issue.

## Sumber

Aturan di repo ini diadaptasi dari dua repo luar yang terverifikasi dan dari skill lokal Yudhis, bukan disalin mentah:

- `miqdadbadjuber/anti-slop` (MIT, commit `aff9f88931fd`, 6 Des 2026), sumber sistem antislop inti dan skill UI, copywriting, manusia, layout mobile, dan kode.
- `Nutlope/hallmark` (MIT, commit `04977e15f3df`, 11 Nov 2026), sumber aturan variasi struktur dan audit desain.
- Skill lokal Yudhis di `~/workspace/custom-skills/`: `antislop`, `antislop-code`, `antislop-copywriting`, `antislop-human`, `antislop-layoutmobile`, `antislop-ui`, `hallmark`, `kill-ai-slop`, `laporan_anti_slop`, `gerbang_kualitas_kode`, `prompt_gambar_anti_slop`.

Detail skor tiap sumber ada di `CURATION.md`. Hasil tes ada di `TESTED.md`.

## Lisensi

MIT. Lihat `LICENSE`. Atribusi sumber asli dipertahankan di `CURATION.md` dan di tiap skill.
