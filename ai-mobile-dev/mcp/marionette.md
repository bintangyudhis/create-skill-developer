# MCP marionette

Server MCP dari `leancodepl/marionette_mcp`. Lisensi Apache 2.0. Repo terverifikasi: 524 stars, push terakhir 2026-12-10, tidak archived.

Sumber: https://github.com/leancodepl/marionette_mcp
Dokumentasi: https://marionette.leancode.co/docs/

## Fungsi

Agen AI berinteraksi dengan aplikasi Flutter yang sedang jalan dalam mode debug. Agen melihat layar, mengetuk, mengetik, membaca log, dan hot reload. Ini Playwright MCP versi Flutter.

## Pasang

1. Tambah paket ke aplikasi dan aktifkan binding hanya di debug:

```bash
flutter pub add marionette_flutter
```

```dart
void main() {
  if (kDebugMode) {
    MarionetteBinding.ensureInitialized();
  } else {
    WidgetsFlutterBinding.ensureInitialized();
  }
  runApp(const MyApp());
}
```

2. Sambungkan agen ke MCP server:

```bash
claude mcp add --transport stdio marionette -- marionette_mcp
```

Atau lewat CLI:

```bash
dart pub global activate marionette_cli
```

3. Jalankan aplikasi dengan `flutter run` dan berikan VM service URI yang tercetak ke agen.

## Perintah yang bisa dilakukan agen

- Membaca widget yang tampil di layar
- Mengetuk, mengetik, dan scroll
- Membaca log aplikasi
- Hot reload dan menulis laporan hasil aksinya

## Batas

- Hanya mode debug. Binding tidak boleh aktif di build rilis.
- Butuh Flutter SDK dan perangkat atau emulator. Keduanya tidak ada di VM ini saat repo ditulis.
- Jangan aktifkan binding di build yang dibagikan ke penguji.
