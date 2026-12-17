# Roadmap

Create Skill Developer adalah satu repo berisi banyak area skill, satu folder per area. Awalnya tiap area adalah repo terpisah di GitHub (program AI Skills Hub). Pada 17 Des 2026, 16 area yang sudah publik digabung ke repo ini supaya tidak menyebar di banyak repo.

## Fase 1: 10 area inti

Area 1 sampai 10 adalah fondasi program: web, mobile, keamanan defensif dan ofensif, bug hunting, video, clone UI dan backend, clipper, dan anti slop. Semua sudah selesai pada 12 Des 2026.

## Fase 2: 8 area tambahan

Alasan tiap area tambahan dibangun:

1. **ai-devops**: deploy dan infra adalah langkah setelah kode jadi, sumber besar dan aktif tersedia.
2. **ai-data-ml**: analisis data dan ML adalah bidang Yudhis sebagai mahasiswa Informatika, sumber terbuka besar tersedia.
3. **ai-testing-qa**: testing adalah pelengkap wajib tiap proyek Fase 2 Yudhis, sumber besar tersedia.
4. **ai-research-docs**: riset dan penulisan teknis adalah kebutuhan kuliah dan publikasi Yudhis, sumber terbuka tersedia.
5. **ai-automation**: otomasi dan scraping adalah area yang paling mudah melanggar aturan, folder ini menjawabnya dengan sumber terverifikasi dan batas etika tertulis.
6. **ai-design-assets**: kebutuhan aset desain untuk agen coding nyata dan berulang, sumber open source besar dan aktif tersedia untuk ikon, font, motion, dan optimasi.
7. **ai-database**: skema, migrasi, dan optimasi query adalah fondasi tiap aplikasi Yudhis (ERP, POS, Billing), sumber terbuka besar tersedia.
8. **ai-agent-setup**: menyiapkan AI agent coding berulang di tiap proyek baru, sumber besar dan aktif tersedia untuk tiap bagiannya, tapi tidak ada satu tempat pun yang mengumpulkan instruksi proyek, memori, subagent, hooks, dan gerbang kualitas dalam bentuk skill siap pakai.

Status per 17 Des 2026: area 1 sampai 16 sudah ada di repo ini. Area 17 (ai-database) dan 18 (ai-agent-setup) kontennya selesai dan dites lokal, tapi belum masuk repo ini karena commit dan push tertunda, sistem memunculkan pemberitahuan risiko eksekusi dan meminta konfirmasi pengguna. Keduanya ditambahkan begitu Yudhis menyetujui.

## Rencana berikut

1. Masukkan ai-database dan ai-agent-setup ke repo ini setelah persetujuan Yudhis, lalu perbarui tabel di `README.md`.
2. Periksa ulang semua tautan sumber tiap bulan. Sumber yang mati atau berganti lisensi dicatat di `CURATION.md` folder yang bersangkutan.
3. Tambah area baru hanya bila ada sumber berkualitas yang belum tercakup dan lolos aturan verifikasi di `CONTRIBUTING.md`. Tidak ada target jumlah area.
4. Jaga skor kurasi: tiap folder tetap memisahkan yang sudah dites dan yang masih `untested` di `TESTED.md`. Folder yang klaim tesnya tidak bisa dibuktikan diperbaiki atau diturunkan statusnya.
5. Perbaiki masalah terbuka di tabel `README.md` satu per satu, mulai dari yang memblokir pemakaian: MCP yang 404, tes kontrak yang belum otomatis, dan perintah pasang MCP yang masih `untested`.
