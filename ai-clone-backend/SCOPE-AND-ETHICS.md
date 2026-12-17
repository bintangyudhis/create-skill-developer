# Ruang Lingkup dan Etika

Dokumen ini mengikat semua isi repo ai-clone-backend. Bila ada konflik antara dokumen ini dan skill atau contoh lain di repo, dokumen ini yang menang.

## Yang boleh

- Mempelajari cara kerja backend dari dokumentasi resmi dan spesifikasi OpenAPI publik.
- Menganalisis API publik yang memberi izin tertulis atau lisensi terbuka, dengan atribusi.
- Menganalisis traffic API milik sendiri, dari aplikasi dan server yang kita kelola.
- Meniru pola arsitektur umum (misal REST, auth token, queue pekerjaan) yang bukan identitas merek.
- Membangun sistem baru yang setara fungsinya dari spesifikasi yang ditulis sendiri.
- Memakai framework dan pustaka open source sesuai lisensinya.

## Yang dilarang

- Mencuri kode sumber, data, atau basis data pihak lain, walau bisa diakses.
- Mengkloning layanan untuk menipu pengguna agar mengira tiruan adalah layanan asli.
- Mengambil data pengguna lain lewat API, scraping, atau celah apa pun.
- Memakai kredensial, token, atau sesi milik orang lain untuk membaca API.
- Meniru branding (nama, logo, dan teks merek) layanan referensi di hasil tiruan.
- Menghapus atau memalsukan atribusi dan lisensi sumber.
- Memakai mode stealth, bypass bot wall, atau teknik apa pun untuk melewati perlindungan API target.

## Aturan kerja

1. Sebelum menganalisis API apa pun, tulis dulu sumber referensi, pemiliknya, dan dasar izinnya. Tanpa dasar izin, pekerjaan tidak dimulai.
2. Semua contoh di repo ini memakai sistem contoh milik sendiri di `examples/bookstore-api/`. Bila pengguna meminta analisis API nyata, agen wajib tanya dulu dasar izinnya dan menolak bila tidak ada.
3. Spesifikasi endpoint ditulis dulu di `templates/endpoint-spec.md` sebelum kode ditulis.
4. Rencana migrasi database ditulis dulu di `templates/db-migration-plan.md` sebelum skema diubah.
5. Hasil tiruan wajib lolos tes kontrak di skill `contract-testing` sebelum dipakai.
6. Data contoh hanya data fiktif. Nama, email, dan isi contoh di repo ini bukan data orang nyata.

## Bila diminta melanggar

Tolak bagian yang melanggar dan tawarkan jalan yang sah: bangun dari spesifikasi publik yang berlisensi terbuka, pakai sistem contoh di repo ini, atau tulis spesifikasi sendiri dari nol. Jelaskan alasannya satu kalimat, tanpa ceramah panjang.
