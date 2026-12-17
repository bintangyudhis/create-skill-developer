# Checklist Rilis Mobile

Jalankan checklist ini sebelum tiap rilis. Satu baris gagal berarti rilis ditahan sampai diperbaiki atau dicatat alasannya.

## Performa

- [ ] Waktu startup dingin di bawah 2 detik di perangkat kelas menengah
- [ ] Scroll daftar panjang tanpa patah (tidak ada jank yang terlihat)
- [ ] Tidak ada pekerjaan berat di thread utama
- [ ] Gambar dimuat dengan ukuran sesuai tampilan, bukan ukuran asli
- [ ] Tes unit dan tes UI lolos: `./gradlew testDebugUnitTest` atau `flutter test`

## Ukuran APK dan AAB

- [ ] Ukuran unduh AAB dicatat: ____ MB
- [ ] Ukuran unduh di bawah 150 MB
- [ ] Resource yang tidak dipakai dihapus (Android: `shrinkResources`, R8 aktif)
- [ ] Hanya arsitektur ABI yang dibutuhkan yang disertakan
- [ ] Aset gambar memakai WebP atau AVIF, bukan PNG besar

## Aksesibilitas

- [ ] Target sentuh minimal 48 dp di semua tombol
- [ ] Kontras teks isi minimal 4.5 banding 1
- [ ] Semua gambar informatif punya deskripsi, gambar hiasan null
- [ ] Layar utama dites dengan TalkBack atau VoiceOver
- [ ] Info tidak disampaikan hanya lewat warna

## Baterai dan jaringan

- [ ] Tidak ada polling berkala saat aplikasi di latar
- [ ] Sinkron memakai WorkManager atau Background Fetch, bukan timer sendiri
- [ ] Panggilan jaringan memakai timeout dan tidak mengulang tanpa batas
- [ ] Lokasi hanya diminta saat fitur membutuhkannya, dan dimatikan setelah selesai
- [ ] Tidak ada wakelock yang tertinggal

## Keamanan dan privasi

- [ ] Tidak ada kunci API atau token di kode dan commit
- [ ] Keystore rilis disimpan di luar repo
- [ ] Data sensitif tidak ditulis ke log
- [ ] Izin yang diminta hanya yang dipakai fitur
- [ ] Kebijakan privasi di Play Console sudah diisi sesuai data yang dikumpulkan

## Rilis

- [ ] `versionCode` naik dari rilis sebelumnya
- [ ] Screenshot Play Store dari build rilis
- [ ] Internal testing jalan minimal 7 hari
- [ ] Akun demo untuk tim review disiapkan bila aplikasi memakai login
