---
name: owasp-checklist
description: Periksa aplikasi web terhadap OWASP Top 10 dan ASVS sebelum rilis. Pakai di hari terakhir proyek sebelum deploy final, dan saat meninjau ulang aplikasi yang sudah jalan.
---

# Checklist OWASP Top 10 dan ASVS

Checklist ini untuk rilis aplikasi web kecil sampai menengah. Isi tiap baris dengan lolos, gagal, atau tidak relevan beserta bukti. Baris tanpa bukti dianggap belum diperiksa.

Sumber: OWASP Top 10 dan OWASP Application Security Verification Standard (ASVS). Lisensi keduanya CC-BY-SA-4.0, lihat `CURATION.md`. Repo OWASP Top 10 di GitHub tercatat tanpa lisensi di API, jadi daftar di sini ditulis ulang dari dokumen OWASP dan hanya dipakai sebagai rujukan, bukan salinan repo.

## OWASP Top 10, 2021

| # | Kategori | Yang diperiksa | Bukti yang dicari |
|---|---|---|---|
| 1 | Broken Access Control | Endpoint cek pemilik di server, role admin tidak bisa dipanggil pengguna biasa | Tes IDOR dua akun, lihat skill `secure-code-review` |
| 2 | Cryptographic Failures | Data sensitif dienkripsi saat transit dan saat disimpan, kata sandi di-hash | HTTPS aktif, bcrypt atau argon2, tidak ada secret di kode |
| 3 | Injection | Query berparameter, output di-encode, tanpa eval pada input pengguna | Hasil Semgrep bersih, lihat skill `sast-dast` |
| 4 | Insecure Design | Threat model dibuat sebelum fitur besar | Dokumen `templates/threat-model.md` terisi |
| 5 | Security Misconfiguration | Debug mati di produksi, header keamanan ada, akun default dihapus | `curl -sI` menunjukkan header, `APP_DEBUG=false` |
| 6 | Vulnerable Components | Dependensi dipindai dan diperbarui | Hasil `pip-audit` atau `npm audit` bersih, lihat skill `dependency-secret-scan` |
| 7 | Auth Failures | Login dibatasi, sesi kedaluwarsa, reset kata sandi aman | Tes login gagal 6 kali dibatasi |
| 8 | Software and Data Integrity | CI memakai action dan dependensi terpin, update otomatis tidak merusak | `templates/ci-security.yml` dipakai |
| 9 | Logging Failures | Login gagal, perubahan akses, dan error keamanan tercatat tanpa kata sandi | Contoh baris log ada dan tidak berisi secret |
| 10 | SSRF | Fetch keluar hanya ke host allowlist, blokir IP privat | Tes fetch ke `http://169.254.169.254` ditolak |

## ASVS, potongan level 1

ASVS level 1 adalah syarat minimum untuk semua aplikasi. Potongan yang paling sering relevan untuk proyek kecil:

**Arsitektur dan desain**

- Semua komunikasi sensitif lewat TLS.
- Komponen pihak ketiga terdaftar dan diperbarui.
- Tidak ada data sensitif di log atau di client storage yang tidak perlu.

**Autentikasi**

- Kata sandi minimal 8 karakter dan diperiksa terhadap daftar kata sandi bocor yang umum.
- Akun terkunci sementara setelah percobaan gagal berulang.
- Verifikasi identitas ulang sebelum aksi sensitif seperti ganti email atau kata sandi.

**Sesi**

- ID sesi acak, tidak bisa ditebak, dan diganti setelah login.
- Sesi kedaluwarsa setelah idle dan ada batas absolut.
- Logout membatalkan sesi di server.

**Otorisasi**

- Cek akses jalan di server pada tiap fungsi dan tiap data.
- Akses ke data dibatasi per pemilik atau per role.

**Validasi dan output**

- Input divalidasi di server dengan whitelist, bukan blacklist.
- Output di-encode sesuai konteks, HTML, atribut, atau JavaScript.
- Upload divalidasi tipe, ukuran, dan isi.

**Penyimpanan data**

- Kata sandi di-hash dengan algoritma yang dirancang untuk kata sandi.
- Kunci enkripsi tidak disimpan bersama data yang dienkripsi.
- Backup diperlakukan sama amannya dengan data produksi.

**Penanganan error dan log**

- Error ke pengguna generik, detail hanya di log server.
- Log tidak berisi kata sandi, token, atau data pribadi yang tidak perlu.

## Cara memakai checklist ini

1. Salin tabel ke issue atau dokumen rilis.
2. Isi kolom bukti dengan perintah yang dijalankan dan hasilnya, bukan dengan kata sudah dicek.
3. Baris gagal masuk ke backlog dengan pemilik dan tanggal. Rilis boleh jalan dengan baris gagal hanya bila pemilik risiko menyetujuinya secara tertulis.
4. Simpan checklist tiap rilis supaya perbandingan antar rilis bisa dilihat.

## Batas

Checklist tidak menggantikan review kode dan tes. Checklist yang dicentang tanpa bukti adalah hiasan. ASVS penuh punya ratusan kontrol, potongan di sini hanya level 1 yang paling sering dipakai proyek kecil. Bila aplikasi menangani data sensitif skala besar, baca ASVS penuh di repo OWASP ASVS.
