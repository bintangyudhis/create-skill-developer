---
name: deploy-strategy
description: "Pilih dan jalankan strategi deploy: rolling, blue-green, dan canary, lengkap dengan rollback dan health check. Pakai saat pengguna minta deploy tanpa downtime, rollback yang aman, atau perbaikan deploy yang mematikan layanan. Hanya untuk sistem milik sendiri."
---

# Strategi Deploy

Sumber: `kubernetes/kubernetes` (Apache-2.0, 128874 stars, commit `b63bb470f728`), `argoproj/argo-cd` (Apache-2.0, 24800 stars, commit `1266aba1f053`), `helm/helm` (Apache-2.0, 30827 stars, commit `3d66be15b64b`), `fluxcd/flux2` (Apache-2.0, 8793 stars, commit `6aedc27d4ce7`). Manifest lengkap ada di `templates/deployment-manifests.md`. Detail skor ada di `CURATION.md`.

## 1. Pilih strategi dari risiko

| Strategi | Cocok untuk | Risiko utama |
|---|---|---|
| Rolling | Deploy rutin, perubahan kecil, satu versi bisa jalan bersama versi lama | Versi lama dan baru jalan bersamaan, jadi kode harus kompatibel ke belakang |
| Blue-green | Rilis besar, butuh rollback instan, traffic bisa dialihkan sekaligus | Butuh resource dua kali lipat selama deploy |
| Canary | Rilis berisiko, butuh bukti dari traffic nyata sebelum penuh | Butuh metrik dan kriteria sukses yang jelas, kalau tidak canary jalan tanpa arti |

Bila tidak ada kriteria sukses yang tertulis, jangan pilih canary. Bila database berubah tidak kompatibel ke belakang, jangan pilih rolling tanpa migrasi bertahap.

## 2. Health check adalah syarat deploy

Deploy tidak dinyatakan selesai bila container hanya jalan. Tiga cek yang wajib ada:

- Liveness: proses masih hidup. Gagal berarti restart container.
- Readiness: aplikasi siap terima traffic. Gagal berarti jangan kirim traffic dulu.
- Endpoint `/health`: mengembalikan 200 hanya bila dependensi penting, contohnya database, benar-benar bisa dihubungi.

Aplikasi demo di repo ini memakai `/health` yang mengembalikan `{"status":"ok"}`. Manifest di `templates/deployment-manifests.md` memakai endpoint itu untuk liveness dan readiness.

## 3. Rolling deploy

Manifest memakai `strategy.type: RollingUpdate` dengan `maxUnavailable: 1` dan `maxSurge: 1`. Urutan yang benar:

1. Migrasi database yang kompatibel ke belakang, bila ada.
2. Deploy versi baru secara bertahap.
3. Periksa metrik error dan latensi selama deploy.
4. Bila error naik, hentikan dan rollback, jangan lanjutkan deploy.

## 4. Blue-green deploy

Dua deployment jalan: `blue` untuk versi lama dan `green` untuk versi baru. Service menunjuk ke satu warna. Pindah traffic dengan mengubah selector Service ke warna baru. Bila gagal, kembalikan selector ke warna lama. Itu rollback blue-green, dan waktunya diukur dalam detik, bukan menit.

## 5. Canary deploy

Canary memakai dua deployment dan Service yang membagi traffic, contohnya 90 persen ke stabil dan 10 persen ke canary. Kriteria sukses ditulis sebelum deploy, contohnya: error 5xx canary tidak lebih dari 1 persen selama 10 menit dan latensi p95 tidak naik lebih dari 20 persen. Bila kriteria gagal, hapus canary dan kembalikan 100 persen ke stabil. Bila lolos, naikkan bertahap ke 50 persen lalu 100 persen.

## 6. Rollback

Rollback adalah perintah, bukan rencana darurat:

```bash
kubectl rollout undo deployment/demo-app
kubectl rollout status deployment/demo-app
```

Aturan rollback:

- Rollback memakai image lama yang sudah teruji, bukan build baru.
- Migrasi database yang merusak tidak bisa di-rollback dengan perintah di atas. Migrasi harus punya rencana turun sendiri.
- Tiap deploy mencatat versi image dan commit. Tanpa catatan itu, rollback menebak-nebak.

Untuk GitOps, rollback dilakukan dengan revert commit di repo Git, lalu Argo CD atau Flux menyinkronkan ulang. Jangan ubah langsung di cluster lalu lupa mencatatnya di Git.

## 7. Contoh input ke output

Input: pengguna minta deploy aplikasi demo tanpa downtime dengan rollback yang jelas.

Output: manifest rolling di `templates/deployment-manifests.md`, health check ke `/health`, dan perintah `kubectl rollout undo` di atas. Manifest sudah diperiksa strukturnya oleh skrip repo ini. Menjalankannya ke cluster nyata masih untested karena tidak ada cluster Kubernetes di VM ini. Lihat `TESTED.md`.

## 8. Batas

- Jangan deploy ke produksi dari mesin lokal tanpa pipeline dan review.
- Jangan jalankan strategi ini terhadap layanan orang lain.
- Deploy yang tidak punya health check dan rollback bukan deploy, itu percobaan.
