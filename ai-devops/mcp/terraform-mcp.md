# MCP Terraform

MCP server resmi Terraform untuk mencari dokumentasi provider, modul, dan pola konfigurasi lewat agen AI. Dipakai untuk memeriksa sintaks dan referensi provider sebelum menulis konfigurasi.

## Sumber terverifikasi

- Repo: https://github.com/hashicorp/terraform-mcp-server
- Lisensi: MPL-2.0
- Stars: 1565 (dicek 13 Des 2026)
- Commit terpin: `90ec6aa2e64cd70cc1d81b482deb060be8f97fa2`
- Update terakhir: 11 Des 2026

## Pasang

Claude Code, tambah lewat CLI:

```bash
claude mcp add terraform npx -y @hashicorp/terraform-mcp-server
```

Tidak butuh token untuk membaca dokumentasi publik. Bila server meminta kredensial registry pribadi, simpan di variabel lingkungan, bukan di berkas yang di-commit.

## Perintah yang bisa dipakai agen

- Cari dokumentasi provider dan resource Terraform
- Periksa argumen dan contoh konfigurasi resource
- Cari modul registry yang cocok dengan kebutuhan

## Contoh input ke output

Input:

```text
Cari argumen resource aws_s3_bucket dan contoh minimalnya.
```

Output yang diharapkan: daftar argumen wajib dan contoh konfigurasi minimal dari dokumentasi resmi.

## Status tes di VM ini

Perintah `claude mcp add` masih untested karena tidak ada instalasi Claude Code di VM ini. Lihat `TESTED.md`. Perintah di atas memakai sintaks dari README resmi repo tersebut.

## Batas

Server ini hanya membaca dokumentasi. Ia tidak menjalankan `plan` atau `apply`, dan tidak menyimpan state. Jangan anggap contoh yang diberikannya sudah sesuai dengan akun cloud-mu tanpa diperiksa dulu.
