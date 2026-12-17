# MCP gradle-mcp

Server MCP dari `rnett/gradle-mcp`. Lisensi Apache 2.0. Repo terverifikasi: 70 stars, push terakhir 2026-12-11, tidak archived.

Sumber: https://github.com/rnett/gradle-mcp
Dokumentasi: https://gradle-mcp.rnett.dev/latest/

## Fungsi

Agen AI menjelajah struktur proyek Gradle, menjalankan task, mengaudit dependensi, dan berinteraksi dengan runtime JVM. Cocok untuk proyek Android yang build Gradle-nya mulai rumit.

## Pasang

Butuh JDK dan JBang. Jalankan lewat JBang:

```bash
jbang run --quiet --fresh gradle-mcp@rnett
```

Konfigurasi manual (sesuaikan dengan dokumentasi resmi bila berubah):

```json
{
  "mcpServers": {
    "gradle-mcp": {
      "command": "jbang",
      "args": ["run", "--quiet", "--fresh", "gradle-mcp@rnett"]
    }
  }
}
```

## Skill bawaan Gradle

Server ini memakai skill resmi dari `gradle/gradle-skills` (Apache 2.0, push terakhir 2026-11-05). Skill `gradle-best-practices` mengaudit build. Pasang skill itu di agen bila tersedia.

## Perintah yang bisa dilakukan agen

- Memetakan modul, task, dan properti proyek multi modul
- Menjalankan task build dan tes di latar dan membaca lognya
- Mengaudit dependensi dan mencari sumber library

## Batas

- Repo kecil (70 stars) tapi aktif dan lisensinya jelas. Pakai dengan hati hati dan periksa perubahan tiap update.
- Butuh JDK dan JBang. Keduanya tidak ada di VM ini saat repo ditulis.
- Jangan beri agen perintah yang mengubah dependensi tanpa review. Perubahan versi library bisa merusak build.
