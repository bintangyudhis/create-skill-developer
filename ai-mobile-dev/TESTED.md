# Hasil Tes

Tanggal tes: 2026-12-12. Semua tes di bawah benar-benar dijalankan di VM ini.

## Yang dites dan lolos

| Tes | Cara | Hasil |
|---|---|---|
| Frontmatter 6 SKILL.md | Parse YAML dengan Python, periksa field `name` dan `description` | Lolos. Semua punya name dan description yang jelas (246 sampai 304 karakter). |
| Aturan tulisan | grep em dash, en dash, emoji, semicolon di semua file md | Lolos. Em dash 0, en dash 0, emoji 0, semicolon 3. Ketiga semicolon ada di potongan kode Dart di `mcp/marionette.md` yang disalin dari README resmi Marionette, karena sintaks Dart mewajibkannya. |
| Tautan internal | Periksa file yang dirujuk di README, skill, MCP, dan template | Lolos. Semua 30 rujukan ada. |
| Secret di commit | grep pola token GitHub, API key, dan AWS key di semua file md | Lolos. Tidak ada secret. |
| Simulasi instalasi skill | Salin 6 skill ke folder tes yang meniru `~/.claude/skills/`, periksa struktur | Lolos. 6 folder dan 6 SKILL.md terbaca. |
| Paket MCP di npm | `npm view` untuk `@mobilenext/mobile-mcp`, `@upstash/context7-mcp`, `agent-device` | Lolos. Versi terbaru: 1.0.21, 4.9.9, 0.22.2. |
| Repo sumber | API GitHub untuk 12 repo yang dipakai dan 4 yang dibuang, periksa ada, lisensi, archived, push terakhir | Lolos. Lihat CURATION.md. |
| Format flow Maestro | Bandingkan contoh YAML di `skills/mobile-testing` dengan contoh di README Maestro | Lolos. Format `appId`, `launchApp`, `tapOn`, `inputText`, `assertVisible` sama persis. |
| Struktur Now in Android | Daftar isi root repo lewat API GitHub | Lolos. Folder `feature`, `core`, `app`, dan `sync` ada seperti yang ditulis di CURATION.md. |

## Yang untested

| Item | Alasan |
|---|---|
| Perintah `claude mcp add` untuk tiap MCP | Claude Code CLI tidak terpasang di VM ini (`which claude` kosong). Perintah ditulis dari README resmi tiap repo, bukan dari hasil jalan. |
| `adb devices` dan emulator Android | `adb` tidak terpasang di VM ini. MCP mobile-mcp, android-pilot, dan agent-device butuh emulator atau perangkat nyata. |
| `./gradlew assembleDebug` dan `./gradlew bundleRelease` | Java dan Gradle tidak terpasang di VM ini. Tidak ada proyek Android contoh yang di-build dari repo ini. |
| `flutter run`, `flutter test`, dan Marionette | Flutter SDK tidak terpasang di VM ini. Binding Marionette hanya untuk debug dan tidak dites. |
| `npx react-native run-android` dan Jest | React Native tidak terpasang di VM ini. |
| `jbang run gradle-mcp@rnett` | JBang dan JDK tidak terpasang di VM ini. Perintah berasal dari README resmi gradle-mcp. |
| `uvx android-pilot` | `uv` tidak terpasang di VM ini. Perintah berasal dari README resmi android-pilot. |
| Contoh alur penuh PRD ke aplikasi ke rilis | Butuh proyek mobile nyata, emulator, dan akun Play Developer. Contoh di tiap SKILL.md adalah contoh tertulis, bukan hasil eksekusi end-to-end. |
| Rilis ke Play Store | Butuh akun Play Developer dan keystore Yudhis. Langkah ditulis dari alur resmi Play Console. |

## Cara mengulang tes

```bash
cd ai-mobile-dev
python3 -c "import glob
for f in sorted(glob.glob('skills/*/SKILL.md')):
    print(f)"
grep -r $'\u2014' --include="*.md" . || echo "em dash 0"
grep -r $'\u2013' --include="*.md" . || echo "en dash 0"
npm view @mobilenext/mobile-mcp version
npm view @upstash/context7-mcp version
npm view agent-device version
```
