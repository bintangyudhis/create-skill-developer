---
name: iac-terraform
description: "Tulis Infrastructure as Code dengan OpenTofu atau Terraform: struktur modul, variabel, output, state, dan contoh yang bisa di-plan. Pakai saat pengguna minta infrastruktur sebagai kode, modul Terraform, atau perbaikan state yang rusak. Contoh utama memakai OpenTofu karena lisensinya MPL-2.0."
---

# IaC Terraform dan OpenTofu

Sumber: `opentofu/opentofu` (MPL-2.0, 31182 stars, commit `7b2d2de40757`) sebagai implementasi utama, `hashicorp/terraform` (BSL 1.1, API GitHub melaporkan NOASSERTION, 50475 stars, commit `ff79b3b490ca`) sebagai referensi, `bridgecrewio/checkov` (Apache-2.0, commit `375ed1dc5ea2`) untuk scan, `hashicorp/terraform-mcp-server` (MPL-2.0, 1565 stars, commit `90ec6aa2e64c`) untuk MCP. Detail skor dan catatan lisensi ada di `CURATION.md`.

## 1. Pilih tool dulu

- Proyek baru: pakai OpenTofu. Lisensinya MPL-2.0 dan sintaks dasarnya sama dengan Terraform.
- Proyek lama yang sudah jalan di Terraform: tetap di Terraform, jangan migrasi tanpa rencana. Migrasi state butuh backup dan tes di lingkungan non produksi.
- Jangan mencampur dua tool dalam satu state. Satu state, satu tool.

## 2. Struktur modul

Struktur baku, lihat `templates/terraform-module.md`:

```text
modules/network/
  main.tf
  variables.tf
  outputs.tf
  README.md
env/dev/
  main.tf
  variables.tf
  outputs.tf
  terraform.tfvars.example
```

Aturan:

- Satu modul satu tanggung jawab. Modul network tidak membuat database.
- Variabel wajib punya `description` dan `type`. Nilai default hanya untuk nilai yang aman.
- Output hanya untuk nilai yang dipakai modul lain atau dibaca operator. Jangan output secret.
- `terraform.tfvars` tidak pernah di-commit. Commit `terraform.tfvars.example` saja.

## 3. State

State adalah sumber kebenaran. Perlakukan seperti database:

- State remote, contohnya S3 dengan lock DynamoDB atau backend setara. Jangan simpan state di repo.
- Kunci state saat apply. Dua apply bersamaan merusak state.
- Backup state sebelum migrasi dan sebelum import resource lama.
- Jangan edit berkas state manual. Pakai `tofu import` dan `tofu state mv`.

## 4. Alur kerja yang benar

```bash
tofu fmt -check
tofu init
tofu validate
tofu plan -out plan.tfplan
tofu apply plan.tfplan
```

Jalankan `fmt`, `validate`, dan `plan` di CI sebelum apply. Apply hanya dari main dan hanya setelah review plan. Perintah `plan` harus dibaca manusia, bukan langsung di-apply buta.

Scan sebelum apply:

```bash
checkov -d env/dev
```

Perbaiki temuan CRITICAL dan HIGH sebelum apply.

## 5. Contoh input ke output

Input: pengguna minta konfigurasi minimal yang bisa di-plan tanpa cloud.

Output: `examples/terraform-minimal/` di repo ini. Isinya hanya `terraform` block, variabel lokal, dan output dari nilai lokal, tanpa provider cloud dan tanpa resource. Jalankan:

```bash
tofu init
tofu plan
```

Hasil yang benar: plan menampilkan 0 resource untuk dibuat dan output nilai lokal. Contoh ini masih untested karena Terraform dan OpenTofu tidak ada di VM ini. Lihat `TESTED.md`.

## 6. Batas

- Contoh minimal memakai sintaks HCL yang sudah diperiksa strukturnya oleh skrip repo ini, tapi belum dijalankan oleh `tofu` atau `terraform` yang asli.
- Jangan apply contoh ini ke akun cloud tanpa mengganti provider dan resource dengan milikmu sendiri.
- Secret provider tidak pernah ditulis di berkas `.tf`. Pakai variabel lingkungan atau secret store.
