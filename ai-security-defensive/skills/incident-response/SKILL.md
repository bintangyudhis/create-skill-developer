---
name: incident-response
description: Tangani kebocoran atau serangan yang sedang terjadi: batasi kerusakan, kumpulkan bukti, pulihkan layanan, dan tulis laporan. Pakai saat ada tanda secret bocor, akun diambil alih, data terekspos, atau layanan diserang.
---

# Incident Response

Saat incident terjadi, urutannya tetap: batasi dulu, kumpulkan bukti, pulihkan, lalu perbaiki akar masalah. Jangan memperbaiki akar masalah sebelum kerusakan dibatasi.

Runbook siap isi ada di `templates/incident-response-runbook.md`.

## Fase 1. Batasi kerusakan, 0 sampai 1 jam

1. Cabut akses yang bocor. Revoke token dan kunci API yang dicurigai, reset kata sandi akun yang diambil alih, dan matikan sesi aktif akun itu.
2. Bila serangan sedang jalan, blokir sumbernya di firewall atau rate limit, dan bila perlu matikan endpoint yang diserang sementara.
3. Jangan hapus log, file, atau akun penyerang dulu. Bukti diperlukan di fase berikut.
4. Catat jam mulai, siapa yang menangani, dan tiap tindakan dengan waktunya.

## Fase 2. Kumpulkan bukti

- Simpan salinan log akses, log aplikasi, dan log auth pada rentang waktu incident.
- Catat endpoint yang diakses, ID yang dipakai, dan data apa yang dibaca atau diubah.
- Bila secret bocor di repo publik, anggap secret itu sudah disalin orang lain. Revoke tetap wajib walau repo sudah dibersihkan.
- Bila data pengguna terekspos, catat jenis data dan jumlah akun yang kena. Angka ini menentukan kewajiban pemberitahuan.

## Fase 3. Pulihkan layanan

1. Terapkan perbaikan darurat: tutup celah yang dipakai, perbaiki konfigurasi, dan perbarui dependensi yang rentan.
2. Uji perbaikan di staging, lalu deploy ke produksi.
3. Pantau log selama 24 jam setelah pemulihan untuk tanda serangan lanjutan.
4. Bila data berubah oleh penyerang, pulihkan dari backup yang bersih dan verifikasi isinya sebelum dibuka ke pengguna.

## Fase 4. Perbaiki akar masalah

- Tulis akar masalah dalam satu kalimat yang bisa diuji. Contoh: endpoint `GET /api/notes/{id}` tidak memeriksa pemilik.
- Perbaiki di kode dan tambah tes regresi yang gagal sebelum perbaikan dan lolos sesudahnya.
- Perbarui threat model dan checklist rilis supaya celah yang sama tertangkap lebih awal.
- Bila akar masalahnya proses, misalnya secret lolos review, tambah pencegahan otomatis seperti pre-commit hook gitleaks.

## Fase 5. Beri tahu yang perlu tahu

- Pengguna yang datanya kena: beri tahu data apa yang terekspos, apa yang sudah dilakukan, dan apa yang harus mereka lakukan.
- Bila ada kewajiban hukum atau kontrak, ikuti aturan itu dan catat buktinya.
- Jangan menutupi skala incident. Laporan yang jujur lebih murah daripada ketahuan menutupi.

## Contoh input ke output

Input: gitleaks menemukan token GitHub yang ter-commit 3 hari lalu di repo publik.

Output langkah:

```text
1. Revoke token di dashboard GitHub, buat token baru.
2. Ganti token di env server dan CI.
3. Bersihkan riwayat dengan git filter-repo, force push, minta semua yang clone untuk clone ulang.
4. Cek log GitHub untuk pemakaian token selama 3 hari itu.
5. Pasang pre-commit hook gitleaks dan tambah cek gitleaks di CI.
6. Tulis laporan satu halaman dengan jam kejadian dan tiap tindakan.
```

## Template laporan incident

- Ringkasan satu paragraf.
- Garis waktu tindakan dengan jam.
- Dampak: layanan, data, dan jumlah akun.
- Akar masalah dan perbaikan.
- Tindakan pencegahan dan pemiliknya.

## Batas

Skill ini untuk incident di sistem yang kamu miliki. Bila incident melibatkan penegak hukum atau data dalam jumlah besar, libatkan pihak yang berwenang dan jangan bertindak sendiri di luar kemampuanmu.
