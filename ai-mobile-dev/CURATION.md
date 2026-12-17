# Kurasi Sumber

Semua sumber di bawah dicek langsung lewat API GitHub pada 2026-12-12. Syarat lolos: repo ada, tidak archived, ada lisensi, push terakhir kurang dari 12 bulan. Kode dibaca lewat README resmi yang diambil lewat API GitHub, bukan dari ingatan.

## Sumber yang dipakai

| Sumber | Stars | Lisensi | Push terakhir | Dipakai untuk | Bukti dan hasil baca kode |
|---|---|---|---|---|---|
| `android/nowinandroid` | 22.192 | Apache 2.0 | 2026-12-11 | Referensi arsitektur di `skills/mobile-architecture` | README menyatakan aplikasi Kotlin dan Compose penuh yang mengikuti best practice Android. Struktur root terverifikasi: folder `feature`, `core`, `app`, dan `sync`. Commit yang dipin: `2982e63cb691ad49cd009aab43dc206fee6699c2`. |
| `flutter/flutter` | 181.594 | BSD-3-Clause | 2026-12-12 | Referensi stack Flutter di `skills/setup-ai-mobile` | Repo utama Flutter. Perintah `flutter doctor` dan `flutter run` berasal dari dokumentasi resmi Flutter. |
| `react/react-native` | 127.103 | MIT | 2026-12-12 | Referensi stack React Native di `skills/setup-ai-mobile` | Repo pindah dari `facebook/react-native` ke `react/react-native`. API mengembalikan Moved Permanently untuk nama lama. |
| `JetBrains/kotlin` | 53.792 | Apache 2.0 | 2026-12-12 | Referensi bahasa Kotlin | Lisensi terverifikasi dari isi `license/LICENSE.txt` (kepala berkas: Apache License Version 2.0). API GitHub tidak mendeteksi lisensinya dari metadata, jadi dicek lewat isi berkas. |
| `mobile-next/mobile-mcp` | 11.303 | Apache 2.0 | 2026-12-10 | MCP emulator dan perangkat di `mcp/mobile-mcp.md` | README dibaca: paket npm `@mobilenext/mobile-mcp`, versi 1.0.21. Perintah `npx -y @mobilenext/mobile-mcp@latest` berasal dari README. |
| `minhalvp/android-mcp-server` | 821 | Apache 2.0 | 2026-12-04 | MCP ADB di `mcp/android-pilot.md` | README dibaca: perintah `uvx android-pilot`, butuh `uv` dan `adb`. Pola snapshot dengan ref elemen (`e1`, `e2`) berasal dari README. |
| `rnett/gradle-mcp` | 70 | Apache 2.0 | 2026-12-11 | MCP build Gradle di `mcp/gradle-mcp.md` | README dibaca: perintah `jbang run --quiet --fresh gradle-mcp@rnett`. Stars kecil tapi repo aktif dan lisensi jelas, jadi dipakai dengan catatan hati hati di dokumen MCP-nya. |
| `leancodepl/marionette_mcp` | 524 | Apache 2.0 | 2026-12-10 | MCP Flutter di `mcp/marionette.md` | README dibaca: `flutter pub add marionette_flutter`, binding hanya di `kDebugMode`, perintah `claude mcp add --transport stdio marionette -- marionette_mcp`. |
| `callstack/agent-device` | 5.705 | MIT | 2026-12-12 | MCP lintas platform di `mcp/agent-device.md` | README dibaca: `npm install -g agent-device@nightly-0.22` lalu `agent-device doctor`. Butuh Node.js 22.12 atau lebih baru. Paket npm stabil 0.22.2. |
| `upstash/context7` | 66.297 | MIT | 2026-12-12 | MCP dokumentasi di `mcp/context7.md` | Repo pindah dari `upstash/context7-mcp` ke `upstash/context7`. Paket npm `@upstash/context7-mcp` versi 4.9.9 terverifikasi lewat `npm view`. |
| `mobile-dev-inc/Maestro` | 16.697 | Apache 2.0 | 2026-12-11 | Tes UI di `skills/mobile-testing` | README dibaca: format flow YAML (`appId`, `launchApp`, `tapOn`, `inputText`, `assertVisible`) sama persis dengan contoh di skill. Maestro juga membawa server MCP sendiri lewat `maestro mcp`. |
| `gradle/gradle-skills` | 85 | Apache 2.0 | 2026-11-05 | Skill resmi Gradle, dirujuk di `mcp/gradle-mcp.md` | Deskripsi resmi: Official Gradle Build Tool skills for agents. Disebut di README gradle-mcp sebagai sumber skill `gradle-best-practices`. |

## Sumber yang dicek lalu dibuang

| Sumber | Alasan dibuang |
|---|---|
| `IlyaGulya/gradle-mcp-server` | Archived. Diganti `rnett/gradle-mcp`. |
| `srmorete/adb-mcp` | Archived. Diganti `minhalvp/android-mcp-server`. |
| `googlesamples/android-architecture` | Repo dialihkan dan sudah tidak jadi acuan utama Google. Diganti `android/nowinandroid`. |
| `appium/appium` | Lolos verifikasi (Apache 2.0, 22.323 stars, push 2026-12-12) tapi tidak dipakai. Maestro sudah mencakup tes E2E dengan setup satu biner tanpa driver, jadi Appium yang butuh WebDriver tidak dimasukkan agar repo tetap ringkas. |

## Atribusi

- Struktur arsitektur di `skills/mobile-architecture` mengikuti Now in Android (Apache 2.0, Google). Kode contoh ditulis ulang dengan nama aplikasi contoh, bukan disalin mentah.
- Contoh flow Maestro di `skills/mobile-testing` mengikuti format contoh di README Maestro (Apache 2.0, mobile-dev-inc).
- Perintah instalasi tiap MCP berasal dari README resmi tiap repo dan dicatat sumbernya di tiap berkas `mcp/`.
- Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`.
