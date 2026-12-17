# MCP mobile-mcp

Server MCP dari `mobile-next/mobile-mcp`. Lisensi Apache 2.0. Repo terverifikasi: 11.303 stars, push terakhir 2026-12-10, tidak archived.

Sumber: https://github.com/mobile-next/mobile-mcp

## Fungsi

Agen AI mengendalikan emulator Android, simulator iOS, dan perangkat nyata lewat snapshot aksesibilitas dan ketuk berbasis koordinat. Cocok untuk memeriksa hasil kerja agen di aplikasi yang sedang jalan.

## Pasang

Paket npm `@mobilenext/mobile-mcp`, versi 1.0.21 saat dicek 2026-12-12.

Claude Code:

```bash
claude mcp add mobile-mcp -- npx -y @mobilenext/mobile-mcp@latest
```

Konfigurasi manual (`.mcp.json` atau `mcpServers`):

```json
{
  "mcpServers": {
    "mobile-mcp": {
      "command": "npx",
      "args": ["-y", "@mobilenext/mobile-mcp@latest"]
    }
  }
}
```

## Syarat

- Emulator Android jalan atau perangkat Android tersambung lewat `adb`
- Untuk iOS: simulator Xcode di macOS

## Perintah yang bisa dilakukan agen

- Membaca layar aplikasi yang sedang jalan
- Mengetuk, menggeser, dan mengetik di aplikasi
- Membuka aplikasi dan memeriksa navigasi

## Batas

- Butuh emulator atau perangkat nyata. Tidak jalan di VM ini tanpa emulator.
- Ketuk berbasis koordinat bisa meleset kalau layout berubah. Perintah berbasis snapshot lebih stabil.
