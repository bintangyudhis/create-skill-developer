# Arsitektur Backend

## Sistem yang ditiru

- Nama sistem referensi:
- Pemilik referensi:
- Dasar izin: milik sendiri / lisensi terbuka (tulis tautan lisensi)
- Tanggal rancangan:

## Ringkasan

- Satu paragraf: apa yang dilakukan sistem ini dan untuk siapa.

## Lapisan

| Lapisan | Isi | Boleh memanggil |
|---|---|---|
| Handler HTTP | Terima request, validasi input, tulis respons | Service |
| Service | Aturan bisnis dan transaksi | Repository, queue |
| Repository | Akses database | Database |
| Queue worker | Pekerjaan latar | Service, repository |

Aturan: handler tidak boleh mengakses database langsung. Service tidak boleh membangun respons HTTP.

## Alur request

1. Request masuk ke handler.
2. Auth diperiksa di sini: (tulis tempatnya, misal middleware sebelum handler).
3. Input divalidasi terhadap skema.
4. Service menjalankan aturan bisnis dalam satu transaksi bila ada lebih dari satu tulis.
5. Respons ditulis sesuai spesifikasi endpoint.

## Auth

- Model auth: (misal token Bearer, sesi, API key)
- Token disimpan sebagai: (misal hash di database, masa berlaku, cara cabut)
- Endpoint yang butuh auth:
- Endpoint publik:

## Queue

| Pekerjaan | Pemicu | Payload | Percobaan ulang | Bila gagal |
|---|---|---|---|---|
| | | | | |

Bila tidak ada queue, tulis "tidak ada queue" dan alasannya.

## Database

- Database yang dipakai:
- Tabel utama:
- Berkas skema:
- Berkas rencana migrasi:

## Batas dan pekerjaan lanjut

- Tulis apa yang belum dirancang dan apa langkah berikutnya.
