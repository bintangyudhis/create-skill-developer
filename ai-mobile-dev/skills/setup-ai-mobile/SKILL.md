---
name: setup-ai-mobile
description: Pasang skill AI untuk proyek mobile dan siapkan struktur awal Android (Kotlin dan Compose), Flutter, atau React Native. Pakai saat memulai proyek mobile baru, saat memasang skill repo ini ke Claude Code atau Cursor, atau saat menyiapkan laptop untuk vibe coding Android.
---

# Setup AI Mobile

## Kapan dipakai

- Proyek mobile baru dari nol
- Memasang skill repo ini ke agen AI
- Menyiapkan mesin untuk build Android, Flutter, atau React Native

## Langkah 1: Pasang agen AI

Pilih satu. Claude Code memakai folder `~/.claude/skills`. Cursor memakai folder `.cursor/skills` di dalam proyek.

```bash
mkdir -p ~/.claude/skills
cp -r skills/setup-ai-mobile ~/.claude/skills/
cp -r skills/mobile-architecture ~/.claude/skills/
cp -r skills/mobile-testing ~/.claude/skills/
cp -r skills/mobile-ui-quality ~/.claude/skills/
cp -r skills/prd-to-mobile-app ~/.claude/skills/
cp -r skills/release-play-store ~/.claude/skills/
```

Untuk Cursor, salin ke `.cursor/skills` di root proyek, bukan ke home.

## Langkah 2: Pasang perkakas platform

### Android (Kotlin dan Compose)

1. Pasang Android Studio dari situs resmi Android Developers.
2. Buka SDK Manager, pasang platform Android terbaru dan Android SDK Platform-Tools (berisi `adb`).
3. Periksa `adb` terlihat:

```bash
adb devices
```

Hasil yang benar: daftar perangkat, walau kosong, tanpa pesan `command not found`.

### Flutter

1. Pasang Flutter SDK dari situs resmi Flutter.
2. Jalankan `flutter doctor` dan ikuti yang masih merah.
3. Periksa perangkat terlihat:

```bash
flutter devices
```

### React Native

1. Pasang Node.js LTS dan Android Studio dengan SDK dan Platform-Tools.
2. Ikuti panduan React Native CLI di situs resmi React Native, bagian Android.
3. Periksa dengan `npx react-native doctor`.

## Langkah 3: Struktur folder awal

### Android (Kotlin dan Compose)

```text
app/src/main/java/com/contoh/aplikasi/
  ui/
    home/
    detail/
  data/
    local/
    remote/
  domain/
    model/
    repository/
  di/
```

### Flutter

```text
lib/
  features/
    home/
    detail/
  data/
  domain/
  core/
test/
```

### React Native

```text
src/
  features/
    home/
    detail/
  data/
  domain/
  core/
```

Aturan: satu fitur satu folder. Kode platform (Android, iOS) tidak dicampur dengan kode domain.

## Langkah 4: Perintah awal untuk agen

Buka proyek, lalu beri perintah yang menyebut skill dan targetnya:

```text
Pakai skill setup-ai-mobile. Buatkan proyek Android baru bernama CatatanKu
dengan Kotlin dan Compose, struktur seperti di skill, dan satu layar
daftar catatan kosong.
```

Agen harus menjawab dengan daftar file yang dibuat dan perintah buildnya, bukan janji saja.

## Langkah 5: Verifikasi setup

Jalankan satu perintah build sebelum menulis fitur:

```bash
./gradlew assembleDebug
```

Untuk Flutter:

```bash
flutter run
```

Untuk React Native:

```bash
npx react-native run-android
```

Build pertama yang lolos adalah bukti setup benar. Kalau gagal, perbaiki setup dulu sebelum lanjut ke fitur.

## Contoh input ke output

Input:

```text
Pakai skill setup-ai-mobile. Siapkan proyek Flutter baru bernama
TulisCepat dengan struktur features, data, dan domain.
```

Output yang benar:

```text
Dibuat:
- lib/features/home/home_page.dart (layar kosong dengan AppBar)
- lib/features/home/home_controller.dart
- lib/data/note_repository.dart
- lib/domain/note.dart
- lib/core/theme.dart

Perintah cek:
- flutter analyze
- flutter test
- flutter run
```

## Hal yang tidak dilakukan skill ini

- Memilihkan nama paket rilis (itu keputusan pemilik produk)
- Mengisi kunci API atau keystore (jangan pernah lewat agen)
- Menjalankan emulator tanpa persetujuan (emulator makan RAM besar)
