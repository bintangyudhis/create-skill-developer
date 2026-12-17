# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 2026-12-12 dan 2026-12-13. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan. Pengecualian dicatat apa adanya di bawah.

## Tabel skor tool

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| semgrep/semgrep | 18317 | LGPL-2.1 | Push terakhir 11 Des 2026 | `b4c8eefe0266` (9 Des 2026) | README, CONTRIBUTING, SECURITY lengkap | Struktur rapi, CLI Python plus engine OCaml. Tidak ada kode mencurigakan pada daftar file dan README. |
| github/codeql | 10488 | MIT | Push terakhir 12 Des 2026 | `39217b4c39ad` (12 Des 2026) | README dan docs lengkap | Repo query dan dokumentasi CodeQL. Tidak ada kode mencurigakan pada daftar file. |
| zaproxy/zaproxy | 16430 | Apache-2.0 | Push terakhir 10 Des 2026 | `e2975f5376cf` (10 Des 2026) | README, wiki, dan panduan lengkap | Proyek Java besar milik OWASP. Tidak ada kode mencurigakan pada daftar file dan README. |
| projectdiscovery/nuclei | 33729 | MIT | Push terakhir 11 Des 2026 | `556c98fcba39` (11 Des 2026) | README dan docs lengkap | Scanner template Go. Tidak ada kode mencurigakan pada daftar file. |
| aquasecurity/trivy | 40172 | Apache-2.0 | Push terakhir 11 Des 2026 | `775a5e4b4ce7` (11 Des 2026) | README dan docs lengkap | Scanner Go. Tidak ada kode mencurigakan pada daftar file. |
| anchore/grype | 13451 | Apache-2.0 | Push terakhir 11 Des 2026 | `8f7a55e8bb64` (11 Des 2026) | README dan docs lengkap | Scanner SBOM Go. Tidak ada kode mencurigakan pada daftar file. |
| anchore/syft | 10054 | Apache-2.0 | Push terakhir 11 Des 2026 | `b13b41161c4f` (11 Des 2026) | README dan docs lengkap | Generator SBOM Go. Tidak ada kode mencurigakan pada daftar file. |
| dependency-check/DependencyCheck | 7824 | Apache-2.0 | Push terakhir 11 Des 2026 | `684fbc77891b` (11 Des 2026) | README dan docs lengkap | Scanner dependensi Java. Tidak ada kode mencurigakan pada daftar file. |
| pypa/pip-audit | 1425 | Apache-2.0 | Push terakhir 1 Des 2026 | `864264baeb9a` (19 Nov 2026) | README dan docs lengkap | Proyek resmi PyPA. Tidak ada kode mencurigakan pada daftar file. |
| gitleaks/gitleaks | 31750 | MIT | Push terakhir 9 Des 2026 | `5f6ec56cfa6f` (23 Okt 2026) | README dan docs lengkap | Scanner secret Go. Tidak ada kode mencurigakan pada daftar file. |
| trufflesecurity/trufflehog | 30031 | AGPL-3.0 | Push terakhir 11 Des 2026 | `0818c00ed22b` (11 Des 2026) | README dan docs lengkap | Scanner secret Go dengan verifikasi. Lisensi AGPL dicatat, tool dipakai sebagai binary, bukan sebagai pustaka. Tidak ada kode mencurigakan pada daftar file. |
| ossf/scorecard | 5919 | Apache-2.0 | Push terakhir 11 Des 2026 | `315fcf486ec3` (8 Des 2026) | README dan docs lengkap | Proyek OpenSSF. Tidak ada kode mencurigakan pada daftar file. |
| github/github-mcp-server | 35219 | MIT | Push terakhir 11 Des 2026 | `4a307cb0dcac` (10 Des 2026) | README dan docs lengkap | Server MCP resmi GitHub. Tidak ada kode mencurigakan pada daftar file. |
| github/codeql-action | 1689 | MIT | Push terakhir 11 Des 2026 | tidak dipin di template, action dipakai dengan tag versi | README lengkap | Action resmi GitHub untuk CodeQL. Tidak ada kode mencurigakan pada daftar file. |

## Tabel skor referensi

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Catatan |
|---|---|---|---|---|---|
| OWASP/ASVS | 3888 | CC-BY-SA-4.0 | Push terakhir 8 Des 2026 | `55c2dab2cbfc` (8 Des 2026) | Standar verifikasi keamanan aplikasi. Dokumen, bukan kode. |
| OWASP/CheatSheetSeries | 34441 | CC-BY-SA-4.0 | Push terakhir 12 Des 2026 | `0b9504fefdb5` (12 Des 2026) | Panduan praktis per topik. Dokumen, bukan kode. |
| OWASP/Top10 | 6717 | NOASSERTION di API GitHub | Push terakhir 24 Sep 2026 | `3a31f35346c3` (24 Sep 2026) | Lisensi tidak tercantum di API, jadi daftar Top 10 di skill `owasp-checklist` ditulis ulang dari dokumen OWASP dan hanya dipakai sebagai rujukan, bukan salinan repo. |

## Skill lokal Yudhis yang diadaptasi

Skill berikut dari `~/workspace/custom-skills/` dibaca lalu ditulis ulang dengan ringkas. Bukan salinan mentah.

| Skill lokal | Dipakai di |
|---|---|
| security-sweep | `skills/secure-code-review`, `skills/dependency-secret-scan` |
| security-audit | `skills/secure-code-review`, `skills/threat-modeling`, `skills/incident-response` |
| gerbang_kualitas_kode | `skills/secure-code-review`, `skills/owasp-checklist` |

Atribusi: dikurasi Yudhis (bintangyudhis).

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| `jeremylong/DependencyCheck` | Repo sudah archived. Rumah resminya pindah ke `dependency-check/DependencyCheck`, yang dipakai di repo ini. |
| `semgrep/mcp` | Repo sudah archived sejak 28 Okt 2025. Server MCP Semgrep tidak dimasukkan. |
| `awslabs/git-secrets` | Push terakhir 17 Sep 2025, lebih dari 12 bulan. Tidak dipakai. |
| `semgrep/semgrep-action` | Action sudah archived sejak 2024. Template CI memakai instalasi Semgrep manual lewat pip, bukan action ini. |
| `gitleaks/gitleaks-action` | Repo ada dan aktif, tapi lisensi tercatat NOASSERTION di API GitHub. Template CI memakai instalasi binary manual, bukan action ini. |
| `modelcontextprotocol/servers` | Repo ada dan aktif, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber utama. |

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Repo besar seperti ZAP dan Trivy tidak mungkin diaudit penuh di sini. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.
