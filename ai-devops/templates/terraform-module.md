# Template Modul Terraform dan OpenTofu

Struktur ini dipakai untuk modul dan environment. Contoh ditulis untuk OpenTofu, dan jalan juga di Terraform untuk sintaks dasar.

## Struktur folder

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

## Contoh modul

`modules/network/main.tf`:

```hcl
terraform {
  required_version = ">= 1.6"
}

variable "name" {
  description = "Nama jaringan"
  type        = string
}

variable "cidr" {
  description = "CIDR jaringan"
  type        = string
  default     = "10.0.0.0/16"
}

output "name" {
  description = "Nama jaringan yang dibuat"
  value       = var.name
}
```

`env/dev/main.tf`:

```hcl
terraform {
  required_version = ">= 1.6"
  backend "local" {
    path = "terraform.tfstate"
  }
}

module "network" {
  source = "../../modules/network"
  name   = "dev-network"
  cidr   = "10.0.0.0/16"
}
```

Catatan: backend `local` di contoh ini hanya untuk latihan. Produksi memakai backend remote dengan lock, contohnya S3 atau setara.

## Contoh konfigurasi minimal

Lihat `examples/terraform-minimal/`. Isinya tanpa provider cloud dan tanpa resource, supaya bisa di-plan tanpa akun cloud.

## Aturan

- Variabel wajib punya `description` dan `type`.
- Jangan output secret.
- `terraform.tfvars` tidak pernah di-commit. Commit `terraform.tfvars.example` saja.
- Jalankan `tofu fmt -check`, `tofu validate`, dan `tofu plan` sebelum apply.
- Scan dengan Checkov sebelum apply.

## Status tes

Contoh minimal untested di VM ini karena Terraform dan OpenTofu tidak ada di VM ini. Strukturnya diperiksa oleh skrip repo ini. Lihat `TESTED.md`.
