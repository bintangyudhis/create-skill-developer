---
name: mobile-testing
description: Tulis dan jalankan tes aplikasi mobile: tes unit untuk logika dan ViewModel, tes UI untuk alur layar, dan screenshot test untuk tampilan. Pakai saat menambah fitur yang butuh tes, saat build gagal karena tes, atau saat menyiapkan bukti visual bahwa tampilan tidak berubah.
---

# Testing Aplikasi Mobile

## Piramida tes

1. Tes unit paling banyak: logika, repository, ViewModel, use case.
2. Tes UI secukupnya: alur utama tiap fitur, bukan semua tombol.
3. Screenshot test sedikit: layar kunci saja (beranda, detail, state kosong, state error).

## Tes unit

### Android

- JUnit 4 atau 5 untuk logika murni.
- ViewModel dites dengan `StateFlow` dan test dispatcher, bukan dengan menjalankan aplikasi.
- Repository dites dengan sumber lokal palsu (fake), bukan database asli.
- Contoh kasus ViewModel daftar catatan:

```text
- Saat dibuka, state awal isLoading true
- Saat repository mengembalikan 2 catatan, state berisi 2 catatan dan isLoading false
- Saat repository gagal, state berisi errorMessage dan daftar tetap kosong
```

### Flutter

- `flutter test` untuk widget test dan unit test.
- Widget test memakai `testWidgets` dan mencari widget lewat `find.text` atau `find.byKey`.

### React Native

- Jest untuk logika dan Testing Library untuk komponen.
- Mock panggilan jaringan di level client, bukan di tiap layar.

## Tes UI

- Satu tes per alur utama: buka aplikasi, tambah catatan, kembali ke daftar, catatan tampil.
- Tes UI memakai ID atau key yang stabil, bukan teks yang gampang berubah.
- Alat yang direkomendasikan:
  - Android: Espresso atau Compose Test
  - Flutter: `flutter test integration_test`
  - Lintas platform: Maestro, repo `mobile-dev-inc/Maestro`, lisensi Apache 2.0. Maestro juga membawa server MCP sendiri lewat perintah `maestro mcp`, jadi agen bisa menjalankan flow yang sama untuk memeriksa hasil kerjanya.
- Contoh alur Maestro dalam YAML:

```yaml
appId: com.contoh.aplikasi
---
- launchApp
- tapOn: "Tambah"
- inputText: "Beli galon"
- tapOn: "Simpan"
- assertVisible: "Beli galon"
```

## Screenshot test

- Rekam screenshot acuan dari layar kunci dalam keadaan data tetap (bukan data acak).
- Jalankan ulang setelah perubahan UI. Perbedaan piksel harus dijelaskan, bukan diabaikan.
- Alat Android: Roborazzi atau Paparazzi. Alat Flutter: `golden_toolkit`.
- Simpan screenshot acuan di repo agar perubahan tampilan terlihat di review.
- Jangan screenshot layar dengan tanggal hari ini atau data acak. Hasilnya tidak stabil.

## Menjalankan tes

```bash
./gradlew testDebugUnitTest
./gradlew connectedDebugAndroidTest
flutter test
flutter test integration_test
npx jest
```

Satu perintah gagal berarti build belum siap. Jangan lanjut ke fitur baru sebelum tes yang gagal diperbaiki atau dicatat alasannya.

## Contoh input ke output

Input:

```text
Pakai skill mobile-testing. Buatkan tes untuk NotesViewModel
yang mengambil daftar dari repository.
```

Output yang benar:

```text
File: app/src/test/java/com/contoh/aplikasi/NotesViewModelTest.kt
Kasus:
1. test loading state saat dibuka
2. test daftar tampil saat repository sukses
3. test error saat repository gagal
Perintah: ./gradlew testDebugUnitTest --tests "*NotesViewModelTest*"
Hasil yang diharapkan: 3 tes lolos, 0 gagal
```

## Hal yang tidak dites di sini

- Performa scroll dan waktu startup (lihat `templates/checklist.md`)
- Tampilan di perangkat fisik lama (butuh perangkat nyata)
- Alur pembayaran Play Store (butuh akun dan produk nyata)
