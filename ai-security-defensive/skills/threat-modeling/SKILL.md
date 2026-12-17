---
name: threat-modeling
description: Petakan aset, ancaman, dan mitigasi sebelum membangun atau sebelum rilis besar. Pakai saat merancang fitur baru, saat membuka permukaan baru seperti upload atau integrasi pihak ketiga, dan saat memutuskan kontrol keamanan apa yang wajib ada.
---

# Threat Modeling

Threat modeling menjawab tiga pertanyaan: apa yang harus dilindungi, siapa yang bisa menyerang, dan kontrol apa yang menutup serangan itu. Kerjakan di awal, bukan setelah celah ditemukan.

Template siap isi ada di `templates/threat-model.md`.

## Langkah

### 1. Tulis ruang lingkup

Satu paragraf: fitur apa, siapa penggunanya, data apa yang mengalir, dan apa yang di luar lingkup. Tanpa batas ini, model melebar tanpa ujung.

### 2. Petakan aset

Daftar aset dan nilainya bagi pemilik dan bagi penyerang. Contoh aset: data pengguna, kata sandi hash, token sesi, kunci API pihak ketiga, file upload, log, dan backup.

### 3. Gambar aliran data

Tulis aliran dalam bentuk daftar, bukan diagram rumit:

```text
Pengguna -> form login -> server -> database pengguna
Server -> API pembayaran pihak ketiga -> webhook -> server
Pengguna -> upload file -> storage -> CDN -> pengguna lain
```

Tiap panah adalah tempat ancaman bisa masuk.

### 4. Kenali ancaman per aliran

Pakai STRIDE sebagai checklist per aliran:

| Huruf | Arti | Contoh |
|---|---|---|
| S | Spoofing | Login dengan identitas orang lain |
| T | Tampering | Mengubah harga di request checkout |
| R | Repudiation | Menyangkal pernah melakukan transaksi |
| I | Information disclosure | Membaca data pengguna lain lewat IDOR |
| D | Denial of service | Membanjiri endpoint upload |
| E | Elevation of privilege | Pengguna biasa memanggil endpoint admin |

### 5. Tulis mitigasi dan sisa risiko

Tiap ancaman berisi mitigasi dan pemiliknya. Bila mitigasi tidak dikerjakan, tulis sebagai risiko yang diterima dengan alasan dan tanggal tinjau ulang. Risiko yang tidak ditulis adalah risiko yang tidak diputuskan.

## Contoh input ke output

Input: fitur upload foto profil di aplikasi dengan login.

Aset: foto pengguna, token sesi, storage file.

Aliran:

```text
Pengguna login -> form upload -> server validasi -> storage -> CDN -> halaman profil
```

Tabel ancaman dan mitigasi:

| Ancaman | Mitigasi |
|---|---|
| Upload file berbahaya, misalnya skrip yang bisa dieksekusi | Whitelist ekstensi dan content type, cek magic bytes, simpan di luar path eksekusi, sajikan dengan `Content-Disposition: attachment` atau content type aman |
| Pengguna A menimpa foto pengguna B | Nama file acak di server, cek pemilik sebelum ganti, jangan pakai nama file dari client |
| File besar membanjiri storage | Batas ukuran 5 MB, rate limit upload, kuota per pengguna |
| Foto berisi data lokasi | Hapus metadata EXIF sebelum disimpan |
| URL file ditebak dan diakses tanpa login | URL acak yang tidak bisa ditebak, atau sajikan lewat route dengan cek akses |

Output akhir: satu dokumen threat model dengan ruang lingkup, daftar aset, aliran, tabel di atas, dan daftar mitigasi yang masuk ke backlog dengan pemilik.

## Kapan mengulang

- Fitur baru menambah aliran data atau pihak ketiga.
- Perubahan auth, role, atau cara sesi disimpan.
- Setelah incident, untuk menutup celah yang sama di tempat lain.

## Batas

Threat model bukan bukti keamanan. Ia hanya daftar ancaman yang dipikirkan. Buktinya tetap dari review kode, scan, dan tes di skill lain repo ini.
