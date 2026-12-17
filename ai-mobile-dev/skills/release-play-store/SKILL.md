---
name: release-play-store
description: Rilis aplikasi Android ke Google Play Store: siapkan App Bundle, jalankan internal testing, lewati review, dan rollout bertahap. Pakai saat aplikasi siap diuji orang lain, saat menyiapkan rilis pertama, atau saat merencanakan rollout dan perbaikan setelah rilis.
---

# Rilis ke Play Store

## Syarat sebelum rilis

- Akun Google Play Developer aktif (biaya sekali 25 dolar).
- Aplikasi punya nama paket tetap. Nama paket tidak bisa diganti setelah rilis pertama.
- App Bundle (AAB) ditandatangani dengan keystore rilis. Simpan keystore dan kata sandinya di luar repo.
- `versionCode` naik di tiap rilis. `versionName` mengikuti versi yang dilihat pengguna.
- Ikon, screenshot, dan deskripsi sudah final. Screenshot diambil dari build rilis, bukan dari emulator debug.

## Langkah 1: Build App Bundle

```bash
./gradlew bundleRelease
```

Untuk Flutter:

```bash
flutter build appbundle --release
```

Periksa ukuran AAB dan ukuran unduh di Play Console. Kalau ukuran unduh di atas 150 MB, perkecil dulu (lihat `templates/checklist.md`).

## Langkah 2: Internal testing

1. Buat rilis di jalur Internal testing di Play Console.
2. Unggah AAB dan catatan rilis.
3. Tambah daftar penguji internal (maksimal 100 alamat email).
4. Bagikan tautan opt-in ke penguji. Penguji memasang dari Play Store, bukan dari APK kiriman chat.
5. Perbaiki crash dan bug yang muncul di laporan pra peluncuran.

Internal testing bukan formalitas. Minimal satu minggu dan minimal lima penguji sebelum naik ke jalur berikut.

## Langkah 3: Closed testing dan review

1. Naik ke Closed testing dengan daftar penguji yang lebih besar.
2. Isi kuesioner konten, privasi, dan keamanan data di Play Console dengan jujur.
3. Kalau aplikasi memakai login, sediakan akun demo untuk tim review Google.
4. Tunggu review. Penolakan dibaca alasannya, diperbaiki, lalu diajukan ulang. Jangan ajukan ulang tanpa perubahan.

## Langkah 4: Production dan rollout bertahap

1. Buat rilis production dari build yang sudah lolos closed testing.
2. Mulai rollout 10 persen. Pantau crash dan rating selama 2 hari.
3. Kalau aman, naik ke 50 persen, lalu 100 persen.
4. Kalau crash naik, hentikan rollout dan perbaiki di jalur internal testing, bukan dengan rilis darurat yang belum dites.

## Setelah rilis

- Pantau Android Vitals di Play Console: crash, ANR, dan waktu startup.
- Jawab ulasan yang melaporkan bug dengan kalimat yang jelas dan tanpa janji tanggal.
- Satu rilis perbaikan hanya berisi perbaikan. Jangan selipkan fitur baru di rilis perbaikan.

## Contoh input ke output

Input:

```text
Pakai skill release-play-store. Aplikasi catatan versi 1.0.0
sudah lolos tes unit dan tes UI. Buatkan rencana rilisnya.
```

Output yang benar:

```text
Build: ./gradlew bundleRelease, versionCode 1, versionName 1.0.0
Jalur 1: Internal testing, 8 penguji, 7 hari, target 0 crash
Jalur 2: Closed testing, 50 penguji, isi kuesioner privasi dan akun demo
Jalur 3: Production, rollout 10 persen 2 hari, lalu 50 persen, lalu 100 persen
Pantau: Android Vitals crash dan ANR tiap pagi selama seminggu
Yang belum siap: screenshot Play Store dan deskripsi final
```

## Hal yang tidak dilakukan skill ini

- Mendaftar akun Play Developer (butuh kartu dan identitas Yudhis sendiri)
- Menyimpan keystore di repo (dilarang, keystore tidak boleh masuk commit)
- Mengajukan banding penolakan atas nama pemilik akun
