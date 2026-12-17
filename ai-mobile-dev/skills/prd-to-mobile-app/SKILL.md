---
name: prd-to-mobile-app
description: Ubah PRD mobile menjadi rencana aplikasi yang bisa dibangun: daftar fitur, modul, layar, model data, dan urutan kerja. Pakai saat PRD sudah diisi, saat mengubah ide aplikasi menjadi daftar tugas, atau saat memecah fitur besar menjadi modul kecil.
---

# PRD ke Aplikasi Mobile

## Kapan dipakai

- `templates/prd-mobile.md` sudah diisi
- Ide aplikasi perlu dipecah jadi modul dan layar
- Fitur besar perlu diurutkan dari yang wajib ke yang bisa ditunda

## Langkah 1: Baca PRD dan tandai yang wajib

Baca PRD sampai habis. Tandai tiap fitur dengan satu label:

- P0: aplikasi tidak bisa dipakai tanpa ini
- P1: penting tapi aplikasi tetap jalan tanpanya
- P2: bisa ditunda ke rilis berikutnya

Kalau semua fitur P0, PRD belum selesai. Minta pemilik produk memilih tiga fitur P0 saja untuk rilis pertama.

## Langkah 2: Petakan fitur ke modul

Satu fitur satu modul. Tulis tabel seperti ini:

| Fitur | Modul | Layar | Data |
|---|---|---|---|
| Daftar catatan | notes | NotesScreen, NoteDetailScreen | Note, Room, API |
| Pencarian | search | SearchScreen | Query lokal |
| Pengaturan | settings | SettingsScreen | Preferences |

Modul yang tidak punya layar dan tidak punya data kemungkinan bukan modul, tapi detail kecil.

## Langkah 3: Tentukan model data

Tulis model tiap modul sebelum menulis UI. Contoh:

```kotlin
data class Note(
    val id: String,
    val title: String,
    val body: String,
    val updatedAt: Long
)
```

Untuk Flutter dan React Native, bentuk modelnya sama, hanya bahasanya beda. Model tidak berisi logika tampilan.

## Langkah 4: Urutkan kerja

Urutan yang aman:

1. Model data dan repository lokal
2. Satu layar utama dengan data palsu, lalu sambung ke repository
3. Tambah, ubah, hapus
4. Navigasi dan detail
5. Sinkron remote dan login, kalau ada
6. Pengaturan dan polish

Jangan mulai dari login kalau fitur utama belum jalan. Login yang rapi di atas aplikasi kosong tidak ada gunanya.

## Langkah 5: Tulis daftar tugas

Tiap tugas punya tiga hal: hasil yang bisa dites, file yang disentuh, dan kriteria selesai. Contoh:

```text
Tugas: layar daftar catatan menampilkan data dari Room
File: NotesScreen, NotesViewModel, NoteRepositoryImpl
Selesai: ./gradlew testDebugUnitTest lolos dan daftar tampil di emulator
```

## Contoh input ke output

Input:

```text
Pakai skill prd-to-mobile-app. PRD aplikasi catatan ada di
templates/prd-mobile.md yang sudah diisi. Buatkan rencana modulnya.
```

Output yang benar:

```text
P0: daftar catatan, tambah catatan, ubah catatan, hapus catatan
P1: pencarian, arsip
P2: sinkron cloud, berbagi catatan

Modul:
- notes: NotesScreen, NoteDetailScreen, Note, NoteRepository
- search: SearchScreen, query lokal atas judul dan isi
- settings: SettingsScreen, tema gelap dan ukuran teks

Urutan kerja:
1. Model Note dan Room
2. Daftar dan detail dengan data lokal
3. Tambah, ubah, hapus
4. Pencarian
5. Pengaturan

Risiko:
- Sinkron cloud butuh akun dan API, jadi P2 dan tidak masuk rilis pertama
```

## Hal yang tidak dilakukan skill ini

- Menulis PRD dari nol (isi dulu `templates/prd-mobile.md`)
- Memutuskan harga dan model bisnis
- Menjanjikan tanggal rilis (itu keputusan pemilik produk)
