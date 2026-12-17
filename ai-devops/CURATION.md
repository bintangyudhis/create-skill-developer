# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 13 Des 2026, memakai token dari credential store VM. Kriteria lolos: repo ada, tidak archived, lisensi jelas, dan push terakhir kurang dari 12 bulan. Angka stars dan push diambil dari respons API pada tanggal itu.

Batas pemeriksaan kode: yang diperiksa adalah metadata API, deskripsi, lisensi, dan aktivitas commit tiap repo, bukan audit baris demi baris seluruh codebase. Repo sebesar Kubernetes dan Grafana tidak mungkin diaudit penuh di satu sesi. Tidak ada kode mencurigakan yang ditemukan pada metadata dan deskripsi yang diperiksa. Bila kamu memakai tool dari repo ini di produksi, jalankan pemindai keamananmu sendiri sebelum deploy, contohnya Trivy dan Checkov yang juga dikurasi di sini.

## Tabel skor

Skor 1 sampai 5 per kolom. Kolom: bintang dan aktivitas, lisensi, bukti nyata, dokumentasi dan issue, hasil baca metadata.

| Sumber | Bintang dan aktivitas | Lisensi | Bukti nyata | Dokumentasi dan issue | Baca metadata | Skor total |
|---|---|---|---|---|---|---|
| `moby/moby` | 5 (72373 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (runtime container yang dipakai Docker) | 5 | 5 | 25 |
| `docker/compose` | 5 (39195 stars, push 11 Des 2026) | 5 (Apache-2.0) | 5 (standar compose multi container) | 5 | 5 | 25 |
| `docker/docs` | 4 (4712 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (dokumentasi resmi Docker) | 5 | 5 | 24 |
| `opentofu/opentofu` | 5 (31182 stars, push 11 Des 2026) | 5 (MPL-2.0) | 5 (fork terbuka Terraform, dipakai produksi) | 5 | 5 | 25 |
| `hashicorp/terraform` | 5 (50475 stars, push 11 Des 2026) | 2 (BSL 1.1, API melaporkan NOASSERTION) | 5 (standar IaC yang paling dikenal) | 5 | 5 | 22 |
| `prometheus/prometheus` | 5 (68410 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (standar metrik dan alert) | 5 | 5 | 25 |
| `prometheus/alertmanager` | 4 (8737 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (routing alert Prometheus) | 5 | 5 | 24 |
| `grafana/grafana` | 5 (78507 stars, push 12 Des 2026) | 3 (AGPL-3.0, copyleft kuat) | 5 (dashboard observability yang paling dipakai) | 5 | 5 | 23 |
| `grafana/loki` | 5 (29638 stars, push 12 Des 2026) | 3 (AGPL-3.0) | 5 (log seperti Prometheus) | 5 | 5 | 23 |
| `open-telemetry/opentelemetry-collector` | 4 (7864 stars, push 11 Des 2026) | 5 (Apache-2.0) | 5 (standar telemetri vendor netral) | 5 | 5 | 24 |
| `kubernetes/kubernetes` | 5 (128874 stars, push 10 Des 2026) | 5 (Apache-2.0) | 5 (orkestrasi container standar) | 5 | 5 | 25 |
| `argoproj/argo-cd` | 5 (24800 stars, push 11 Des 2026) | 5 (Apache-2.0) | 5 (GitOps deploy deklaratif) | 5 | 5 | 25 |
| `helm/helm` | 5 (30827 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (package manager Kubernetes) | 5 | 5 | 25 |
| `fluxcd/flux2` | 4 (8793 stars, push 10 Des 2026) | 5 (Apache-2.0) | 5 (GitOps alternatif Argo CD) | 5 | 5 | 24 |
| `aquasecurity/trivy` | 5 (40176 stars, push 11 Des 2026) | 5 (Apache-2.0) | 5 (scan image, secret, dan SBOM) | 5 | 5 | 25 |
| `hadolint/hadolint` | 4 (12577 stars, push 8 Des 2026) | 4 (GPL-3.0) | 5 (linter Dockerfile standar) | 5 | 5 | 23 |
| `bridgecrewio/checkov` | 4 (9218 stars, push 2 Des 2026) | 5 (Apache-2.0) | 5 (scan IaC dan Dockerfile) | 5 | 5 | 24 |
| `louislam/uptime-kuma` | 5 (95469 stars, push 12 Des 2026) | 5 (MIT) | 5 (monitoring uptime self hosted) | 5 | 5 | 25 |
| `nektos/act` | 5 (72925 stars, push 1 Des 2026) | 5 (MIT) | 5 (jalankan GitHub Actions secara lokal) | 5 | 5 | 25 |
| `github/github-mcp-server` | 5 (35219 stars, push 11 Des 2026) | 5 (MIT) | 5 (MCP resmi GitHub) | 5 | 5 | 25 |
| `hashicorp/terraform-mcp-server` | 3 (1565 stars, push 11 Des 2026) | 5 (MPL-2.0) | 4 (MCP resmi Terraform, masih muda) | 4 | 5 | 21 |
| `ansible/ansible` | 5 (71705 stars, push 11 Des 2026) | 4 (GPL-3.0) | 5 (otomasi konfigurasi server) | 5 | 5 | 24 |

## Commit terpin

Commit HEAD branch default pada 13 Des 2026, diambil lewat API GitHub:

| Repo | Commit | Tanggal |
|---|---|---|
| `moby/moby` | `b006e92f1dfd32a3e61dd444c71d451a7ae67d33` | 12 Des 2026 |
| `docker/compose` | `0efe34149d01d05f05f33f176de96509a7eb4a3d` | 11 Des 2026 |
| `docker/docs` | `79433868d479` | 11 Des 2026 |
| `opentofu/opentofu` | `7b2d2de40757` | 8 Des 2026 |
| `hashicorp/terraform` | `ff79b3b490ca` | 8 Des 2026 |
| `prometheus/prometheus` | `d1b193ef81573662daefb7d03f52f08eb9f25d11` | 11 Des 2026 |
| `prometheus/alertmanager` | `e8a62d4ce977` | 12 Des 2026 |
| `grafana/grafana` | `d7c37f0bb06361a4834cdbdea0fdc27f4cad8cf7` | 12 Des 2026 |
| `grafana/loki` | `5e75c5df94590a76c33a282cc2930fd051741c51` | 11 Des 2026 |
| `open-telemetry/opentelemetry-collector` | `e36f0f593dca0ab02f9048719e6f52ea6b87a707` | 11 Des 2026 |
| `kubernetes/kubernetes` | `b63bb470f728d1215ebf2aa9c11c91ca3cdcd210` | 9 Des 2026 |
| `argoproj/argo-cd` | `1266aba1f0539bfcb5eb5ec587cd1bfa1a6bab37` | 11 Des 2026 |
| `helm/helm` | `3d66be15b64b1b07483b4e3a10a4f0cdbee2cc13` | 12 Des 2026 |
| `fluxcd/flux2` | `6aedc27d4ce7a3966234b8b9be194245ce41103f` | 10 Des 2026 |
| `aquasecurity/trivy` | `775a5e4b4ce7cf30904ef7fda1ad0701be15d868` | 11 Des 2026 |
| `hadolint/hadolint` | `4c99fc1cc39bd8611a64b8b8c299c5a6fb77f5b1` | 8 Des 2026 |
| `bridgecrewio/checkov` | `375ed1dc5ea2cf679e6fa60fd4777d62d18ca1cf` | 2 Des 2026 |
| `louislam/uptime-kuma` | `345293f809d2baa6dfb7f9368fa40b4327c69d94` | 11 Des 2026 |
| `nektos/act` | `9ae6f10002ba61c3af7112d2a2df1458e22d872a` | 19 Nov 2026 |
| `github/github-mcp-server` | `4a307cb0dcac677c66d1df04b346a3745bcceefb` | 10 Des 2026 |
| `hashicorp/terraform-mcp-server` | `90ec6aa2e64cd70cc1d81b482deb060be8f97fa2` | 11 Des 2026 |
| `ansible/ansible` | tidak dipin di contoh, hanya referensi | 11 Des 2026 |

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| `docker/mcp` | API GitHub mengembalikan 404 pada 13 Des 2026. Repo tidak ada atau sudah dipindah. Tidak ada MCP Docker di repo ini. |
| `hashicorp/terraform` sebagai implementasi utama | Lisensi BSL 1.1, bukan lisensi OSI. API GitHub melaporkan NOASSERTION. Dipakai sebagai referensi saja. Implementasi contoh memakai OpenTofu (MPL-2.0). |
| `modelcontextprotocol/servers` | Tidak dipakai. Repo saudara di program ini sudah mencatat lisensinya NOASSERTION. MCP di repo ini hanya dua server resmi yang lisensinya jelas. |

## Catatan lisensi

- Grafana dan Loki memakai AGPL-3.0. Repo ini hanya menautkan dan mencontohkan konfigurasinya, tidak menyalin kodenya. Bila kamu memodifikasi dan menjalankan Grafana atau Loki sebagai layanan jaringan, kewajiban AGPL berlaku. Baca lisensinya sebelum deploy.
- Hadolint dan Ansible memakai GPL-3.0. Repo ini hanya menautkan dan mencontohkan pemakaiannya, tidak menyalin kodenya.
- Terraform memakai BSL 1.1. Contoh IaC di repo ini ditulis untuk OpenTofu dan Terraform karena sintaks dasarnya sama, tapi rekomendasi repo ini adalah OpenTofu.
- Semua contoh kode di repo ini ditulis sendiri dari dokumentasi sumber, bukan salinan mentah, dan dilisensikan MIT seperti isi repo ini.
