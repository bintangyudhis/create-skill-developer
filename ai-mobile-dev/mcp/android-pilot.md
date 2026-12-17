# MCP android-pilot

Server MCP dari `minhalvp/android-mcp-server`. Lisensi Apache 2.0. Repo terverifikasi: 821 stars, push terakhir 2026-12-04, tidak archived.

Sumber: https://github.com/minhalvp/android-mcp-server

## Fungsi

Agen AI mengendalikan HP atau emulator Android lewat `adb`. Bedanya dari MCP lain: `snapshot` memberi tiap elemen yang bisa ditekan sebuah ref (`e1`, `e2`), jadi agen mengetuk ref, bukan menebak koordinat piksel.

## Pasang

Butuh `uv` dari Astral dan `adb` di PATH. Perangkat harus mengaktifkan USB debugging, atau pakai emulator.

Claude Code:

```bash
claude mcp add android -- uvx android-pilot
```

Konfigurasi manual:

```json
{
  "mcpServers": {
    "android": {
      "command": "uvx",
      "args": ["android-pilot"]
    }
  }
}
```

Periksa perangkat terlihat:

```bash
adb devices
```

## Perintah yang bisa dilakukan agen

- `snapshot`: baca layar sebagai teks dengan ref elemen
- `tap`: ketuk elemen lewat ref
- Membaca teks layar dan mengisi input

## Batas

- Butuh `uv` dan `adb`. Keduanya tidak ada di VM ini saat repo ditulis.
- Hanya Android. Untuk iOS pakai `mcp/mobile-mcp.md`.
- Server menolak bertindak kalau layar berubah di tengah jalan. Itu sengaja, demi keamanan.
