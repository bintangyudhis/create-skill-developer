# Contoh Terraform Minimal

Konfigurasi tanpa provider cloud dan tanpa resource. Tujuannya hanya menunjukkan struktur variabel, lokal, dan output yang bisa di-plan tanpa akun cloud.

```bash
tofu init
tofu plan
```

Hasil yang benar: plan menampilkan 0 resource untuk dibuat dan output `label` bernilai `demo-app-dev`.

Contoh ini masih untested karena Terraform dan OpenTofu tidak ada di VM ini. Lihat `TESTED.md`.
