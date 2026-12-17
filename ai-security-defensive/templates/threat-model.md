# Template Threat Model

## Ruang lingkup

Fitur apa, siapa pengguna, data apa yang mengalir, dan apa yang di luar lingkup.

## Aset

| Aset | Nilai bagi pemilik | Nilai bagi penyerang |
|---|---|---|
| | | |

## Aliran data

Tulis tiap aliran sebagai satu baris:

```text
Pengguna -> form login -> server -> database pengguna
```

## Ancaman dan mitigasi

Pakai STRIDE: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.

| Aliran | Ancaman | STRIDE | Mitigasi | Pemilik | Status |
|---|---|---|---|---|---|
| | | | | | |

## Risiko yang diterima

Tulis risiko yang sengaja tidak dimitigasi, alasan, dan tanggal tinjau ulang.

| Risiko | Alasan diterima | Tinjau ulang |
|---|---|---|
| | | |

## Tinjau ulang

Threat model ini ditinjau ulang saat: fitur baru menambah aliran data, perubahan auth atau role, dan setelah incident.
