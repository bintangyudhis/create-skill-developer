---
name: web-vuln-sqli
description: Uji SQL injection di lab sendiri dan buktikan temuan tanpa merusak data. Pakai saat perlu memeriksa parameter yang masuk ke query database, membedakan error asli dari tebakan, dan menulis rekomendasi perbaikan berupa query berparameter.
---

# SQL Injection dari Sudut Penyerang

SQL injection terjadi bila input pengguna dirangkai langsung ke query database. Penyerang bisa membaca data yang tidak seharusnya ia lihat.

Batas: hanya uji di lab sendiri, misalnya DVWA atau Juice Shop di mesin sendiri. Jangan uji form login atau kolom cari situs orang lain.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: OWASP WSTG dan OWASP CheatSheetSeries.

## Cara mengenali

1. Cari parameter yang masuk ke database: kolom cari, filter produk, id di URL.
2. Kirim satu tanda kutip `'` dan lihat respons. Bila halaman error atau perilakunya berubah dibanding input normal, itu sinyal, bukan bukti.
3. Kirim input normal dan input dengan kutip yang ditutup benar, lalu bandingkan. Bila keduanya konsisten, lanjut ke pembuktian baca saja.

## Pembuktian tanpa merusak

Buktikan dengan membaca, bukan menulis. Contoh yang aman di lab sendiri:

- Kondisi benar lawan salah: `1 AND 1=1` memberi hasil normal, `1 AND 1=2` memberi hasil kosong. Beda ini membuktikan input sampai ke query.
- Ambil satu nilai yang sudah kamu ketahui dari akun demomu sendiri, misalnya nama pengguna akun demo. Jangan dump seluruh tabel.
- Jangan pakai perintah yang menulis, menghapus, atau mengubah data, misalnya `DROP`, `DELETE`, `UPDATE`, atau `INSERT`. Jangan pakai `UNION` untuk menarik kolom yang bukan milikmu.

## Contoh input ke output di DVWA lokal

DVWA dijalankan di mesin sendiri pada level low. Input di kolom User ID:

```text
1' AND 1=1 --
```

Output: profil pengguna id 1 tampil normal.

```text
1' AND 1=2 --
```

Output: tidak ada profil yang tampil.

Beda dua respons ini membuktikan parameter id masuk ke query tanpa sanitasi. Ini contoh dari dokumentasi DVWA dan OWASP WSTG, bukan hasil tes di VM ini. DVWA tidak dijalankan di VM ini, lihat `TESTED.md`.

## Contoh input ke output di lab repo ini

Lab di repo ini tidak memakai database, jadi SQLi tidak berlaku di sana. Pakai lab ini untuk XSS, IDOR, dan SSRF, dan pakai DVWA atau Juice Shop lokal untuk SQLi.

## Rekomendasi perbaikan

- Pakai query berparameter atau ORM, jangan rangkai string query dari input.
- Beri akun database hak seminimal mungkin, misalnya hanya SELECT di tabel yang perlu.
- Tampilkan pesan error umum ke pengguna, simpan detail error di log server saja.
- Uji ulang dengan input yang sama setelah perbaikan, dan pastikan responsnya sama untuk input benar dan salah.

## Batas

- Tool otomatis seperti sqlmap tidak dipakai di repo ini. Lisensinya tidak tercantum di API GitHub, jadi tidak lolos kurasi, lihat `CURATION.md`. Uji manual di atas cukup untuk membuktikan celah.
- Satu error database bukan bukti eksploitasi. Bukti adalah beda respons yang konsisten dan bisa diulang.
- Jangan simpan data yang terbaca dari lab yang berisi data orang lain. Lab di sini berisi data fiktif.
