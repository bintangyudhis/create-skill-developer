# Kontribusi

Create Skill Developer adalah satu repo berisi banyak area skill, satu folder per area. Kontribusi yang diterima: perbaikan tabel indeks di `README.md`, perbaikan panduan pasang, perbaikan skill atau MCP di folder yang sudah ada, dan usulan area skill baru.

## Cara mengusulkan area skill baru

1. Buka issue dengan nama folder yang diusulkan dan bidang yang dicakupnya.
2. Tulis sumber utama yang akan dikurasi, minimal 3 sumber, lengkap dengan tautan dan lisensi masing-masing.
3. Tulis kenapa area ini belum tercakup oleh folder yang ada.
4. Tunggu persetujuan sebelum menulis skill. Folder yang ditulis tanpa persetujuan tidak diterima.

## Aturan verifikasi sumber

1. Sumber harus hidup. Periksa lewat API atau halaman sumbernya langsung, jangan mengarang statusnya.
2. Lisensi sumber harus jelas dan diizinkan untuk dipakai ulang dengan atribusi. Sumber tanpa lisensi tidak dipakai.
3. Sumber harus diperbarui kurang dari 12 bulan terakhir, kecuali sumber itu memang standar yang stabil dan masih dipakai luas. Tulis tanggal periksa terakhir di `CURATION.md`.
4. Tidak ada salin buta. Tautkan sumber asli, pin commit atau versi yang dipakai, dan tulis atribusi pembuat asli.
5. Folder ofensif, bug hunting, dan clone wajib punya `SCOPE-AND-ETHICS.md` yang menulis batas pemakaian yang diizinkan dan yang dilarang.

## Aturan isi folder

1. Setiap folder area berisi `README.md`, `CURATION.md`, `TESTED.md`, `LICENSE`, folder `skills/`, dan folder `mcp/` bila ada MCP.
2. Setiap skill adalah folder berisi `SKILL.md` dengan frontmatter nama dan deskripsi kapan skill itu dipicu.
3. `TESTED.md` memisahkan yang sudah dites nyata dan yang masih `untested`. Jangan mengklaim tes yang tidak dijalankan.
4. Jangan commit secret, token, atau kunci API. Contoh konfigurasi memakai nilai pengganti yang jelas palsu.

## Aturan tulisan

1. Tanpa em dash dan en dash. Pakai koma, titik, atau kata penghubung.
2. Tanpa emoji di dokumen.
3. Bahasa lugas, tanpa basa-basi, tanpa kata hiasan marketing.
4. Klaim selalu disertai bukti atau sumber. Angka tanpa sumber tidak ditulis.
