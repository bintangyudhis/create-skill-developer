# ai-design-assets

Skill gambar, logo, ikon, motion, dan optimasi aset web dari sumber open source terverifikasi. Repo ini berisi lima skill siap pakai untuk agen coding, dua contoh aset asli, dan satu skrip pemeriksa aset.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber. Lihat `TESTED.md` untuk hasil tes yang benar-benar dijalankan.

## Mulai dalam 5 menit

1. Pilih skill yang kamu butuhkan. Daftar lengkap ada di bawah.
2. Salin folder skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/ikon-open-source ~/.claude/skills/
cp -r skills/aset-web-cepat ~/.claude/skills/
```

Untuk Cursor, salin ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

3. Buka contoh ikon di `examples/ikon-contoh/contoh-ikon.html` di browser. Ikon di sana adalah berkas SVG asli dari Lucide dan Tabler, bukan gambar tiruan.
4. Jalankan skrip pemeriksa aset pada folder contoh:

```bash
python3 examples/aset-contoh/cek-aset.py examples
```

Hasil yang benar: skrip melaporkan tiap berkas beserta ukurannya dan keluar dengan kode nol. Angka hasil tes ada di `TESTED.md`.

5. Sebelum memakai aset apa pun, baca bagian etika di bawah. Aset tanpa lisensi yang jelas tidak dipakai di repo ini.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/prompt-gambar-konsisten` | Prompt gambar yang konsisten: gaya, palet, komposisi, cara memeriksa hasil, cara memperbaiki prompt yang gagal |
| `skills/logo-sederhana` | Merancang logo sederhana: bentuk, tipografi, varian, dengan contoh logo asli |
| `skills/ikon-open-source` | Memakai dan menyesuaikan set ikon open source: Lucide, Tabler, Heroicons, konsistensi ukuran dan ketebalan |
| `skills/motion-ui` | Animasi UI dasar, transisi, dan motion graphics sederhana dengan contoh nyata |
| `skills/aset-web-cepat` | Memilih dan mengoptimasi aset: format, ukuran, kompresi, agar halaman tetap cepat |
| `examples/logo-contoh` | Logo asli "Kopi Pagi" karya repo ini: versi warna dan versi satu warna |
| `examples/ikon-contoh` | Ikon SVG asli Lucide dan Tabler plus halaman demo pemakaian |
| `examples/motion-contoh` | Demo animasi CSS murni dan contoh kode Motion dan anime.js |
| `examples/aset-contoh` | Skrip `cek-aset.py` untuk memeriksa ukuran dan format aset |
| `examples/prompt-gambar-contoh.md` | Contoh prompt gagal dan prompt yang diperbaiki |

## Sumber utama yang terverifikasi

Semua sumber dicek langsung lewat API GitHub pada 13 Desember 2026: repo ada, tidak archived, ada lisensi terbuka, push terakhir kurang dari 12 bulan. Detail dan hash commit terpin ada di `CURATION.md`.

| Sumber | Pakai untuk | Lisensi |
|---|---|---|
| lucide-icons/lucide | Ikon utama | ISC |
| tabler/tabler-icons | Ikon alternatif | MIT |
| tailwindlabs/heroicons | Ikon untuk UI Tailwind | MIT |
| FortAwesome/Font-Awesome | Ikon dan font, versi gratis | Gratis, ikon CC BY 4.0, font OFL 1.1 |
| iconoir-icons/iconoir | Ikon alternatif | MIT |
| google/fonts | Font open source | OFL 1.1 atau Apache 2.0 per font |
| fontsource/fontsource | Font web self-host | MIT |
| simple-icons/simple-icons | Ikon merek, hanya sebagai referensi | CC0 1.0 |
| pheralb/svgl | Logo merek SVG, hanya sebagai referensi | MIT |
| wordpress/openverse | Foto dan ilustrasi CC | MIT |
| motiondivision/motion | Animasi UI | MIT |
| juliangarnier/anime | Animasi JavaScript | MIT |
| lovell/sharp | Optimasi gambar | Apache 2.0 |
| GoogleChromeLabs/squoosh | Kompresi gambar di browser | Apache 2.0 |
| svg/svgo | Optimasi SVG | MIT |

## Etika aset, wajib dibaca

1. Hanya aset berlisensi terbuka (MIT, Apache, CC0, OFL, ISC, dan sejenisnya) atau aset buatan sendiri yang dipakai di repo ini.
2. Jangan memakai font, gambar, logo, atau ikon berhak cipta tanpa lisensi yang jelas. Bila lisensi sebuah sumber tidak jelas, sumber itu dibuang dan dicatat di `CURATION.md`.
3. Jangan meniru logo atau branding merek untuk menipu. Ikon merek dari Simple Icons dan SVGL hanya dipakai sebagai referensi visual atau untuk menyebut merek yang memang dipakai, bukan untuk mengaku sebagai merek itu. Merek dagang tetap milik pemiliknya walau ikonnya CC0 atau MIT.
4. Foto dan ilustrasi dari Openverse harus dicek lisensinya satu per satu. Lisensi CC BY menuntut atribusi nama pembuat. Lisensi CC0 tidak menuntut atribusi.
5. Gambar hasil generate AI bukan aset berlisensi terbuka. Periksa syarat layanan generator yang kamu pakai sebelum memakai hasilnya untuk klien atau produk komersial.
6. Logo contoh di repo ini, "Kopi Pagi", adalah karya asli repo ini dengan lisensi MIT. Logo itu fiktif dan tidak meniru merek kopi mana pun.

## Aturan tulisan repo ini

Semua dokumen di repo ini mengikuti aturan yang sama, tanpa kecuali:

- Tanpa karakter em dash (U+2014) dan tanpa karakter en dash (U+2013). Pakai koma, titik, titik dua, atau tanda kurung.
- Titik koma seminimal mungkin.
- Tanpa emoji.
- Bahasa lugas, tanpa kata marketing hasil generate.

## Lisensi

Karya asli repo ini, termasuk semua skill, contoh logo, dan skrip, berlisensi MIT. Lihat `LICENSE`. Sumber luar tetap memakai lisensi masing-masing, lihat tabel di atas dan `CURATION.md`.
