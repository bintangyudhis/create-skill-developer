# Template Laporan Review Keamanan

## Info

- Proyek:
- Commit atau versi yang direview:
- Tanggal:
- Reviewer:

## Ruang lingkup

Bagian kode atau fitur yang direview dan yang di luar lingkup.

## Ringkasan

- Temuan critical:
- Temuan high:
- Temuan medium:
- Temuan low:
- Temuan informational:

## Temuan

Ulangi blok ini per temuan.

### Temuan 1, severity

- Lokasi: file dan baris
- Input pemicu:
- Batas yang dilanggar:
- Dampak nyata:
- Perbaikan terkecil:
- Status: terbuka / diperbaiki / diterima sebagai risiko

## Hasil scan

| Tool | Perintah | Hasil |
|---|---|---|
| Semgrep | `semgrep --config auto .` | |
| Gitleaks | `gitleaks detect --source .` | |
| pip-audit / npm audit | | |
| Trivy | `trivy fs .` | |

## Yang tidak teruji

Tulis bagian yang tidak sempat diuji dan alasannya. Jangan kosongkan bila memang ada.

## Kesimpulan

Satu paragraf: apakah proyek siap rilis, dengan syarat apa.
