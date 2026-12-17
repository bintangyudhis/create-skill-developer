---
name: vuln-idor
description: Uji Insecure Direct Object Reference di dalam scope resmi dan buktikan akses data orang lain tanpa merusak. Pakai saat menemukan parameter id, user_id, atau order_id di URL atau API, dan saat perlu menulis dampak IDOR untuk laporan bounty.
---

# IDOR dari Sudut Pemburu Bug

IDOR terjadi bila server menerima pengenal objek dari pengguna tanpa memeriksa apakah pengguna itu pemilik objeknya. Ganti id, data orang lain tampil. Itu intinya.

Batas: hanya uji di lab sendiri atau di program bounty resmi yang mengizinkan. Buktikan dengan akun demomu sendiri. Jangan membaca, menyalin, atau menyebarkan data pengguna lain. Bila satu baris data bocor, itu cukup sebagai bukti. Berhenti di sana.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: OWASP WSTG dan OWASP CheatSheetSeries.

## Langkah 1. Temukan pengenal objek

Cari parameter yang menunjuk ke data milik pengguna: `id`, `user_id`, `order_id`, `file`, `invoice`. Catat dari mana nilainya berasal, misalnya URL profil atau respons API.

## Langkah 2. Buat dua akun demo

Di program bounty, pakai dua akun milikmu sendiri. Akun A membuat data, akun B mencoba mengambil data akun A. Di lab repo ini, pengguna sudah tersedia sebagai data fiktif.

## Langkah 3. Uji ganti id dari akun B

Minta objek milik akun A memakai sesi akun B. Bila server mengembalikan data akun A, celah terbukti.

## Contoh input ke output nyata di lab repo ini

Jalankan lab dulu:

```bash
python3 examples/lab/lab.py
```

Akun demo meminta profilnya sendiri:

```bash
curl -s "http://127.0.0.1:8766/user?id=1"
```

Output nyata dari tes di VM ini pada 2026-12-13:

```text
<h1>Andi (akun demo)</h1><p>Email: andi@lab.local</p><p>Saldo: Rp100000</p>
```

Ganti id ke pengguna lain:

```bash
curl -s "http://127.0.0.1:8766/user?id=2"
```

Output nyata:

```text
<h1>Budi (pengguna lain)</h1><p>Email: budi@lab.local</p><p>Saldo: Rp250000</p>
```

Tidak ada login dan tidak ada cek pemilik. Data Budi tampil hanya dengan mengganti angka. Itu bukti IDOR di lab ini.

## Langkah 4. Uji variasi pengenal

Bila id angka gagal, coba variasi ini satu per satu dan catat respons tiap variasi:

- UUID atau hash dari objek lain yang kamu buat sendiri.
- Parameter di body POST atau header, bukan hanya di URL.
- IDOR di endpoint tulis, misalnya ganti `order_id` di request ubah alamat. Uji tulis hanya di lab sendiri, jangan ubah data orang lain di program nyata.

## Langkah 5. Tulis dampak

Dampak IDOR diukur dari data yang bocor dan dari aksi yang bisa dilakukan:

- Baca saja: alamat, saldo, dokumen, riwayat pesanan.
- Tulis: ubah profil, batalkan pesanan, ganti alamat kirim orang lain.
- Gabungan: IDOR baca plus IDOR tulis di objek yang sama menaikkan severity.

Contoh kalimat dampak untuk laporan: "Pengguna yang login bisa membaca saldo dan email pengguna lain hanya dengan mengganti parameter id. Tidak ada cek kepemilikan di server."

## Perbaikan yang disarankan

- Cek kepemilikan di server pada setiap request yang memakai pengenal objek.
- Pakai pengenal acak yang tidak bisa ditebak, misalnya UUID, sebagai lapisan tambahan, bukan pengganti cek kepemilikan.
- Jangan andalkan menyembunyikan id di halaman. Pengenal tetap terlihat di request.
