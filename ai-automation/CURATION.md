# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 13 Des 2026, memakai
token dari credential store VM. Kriteria lolos: repo ada, tidak
archived, lisensi jelas, dan push terakhir kurang dari 12 bulan. Angka
stars dan push diambil dari respons API pada tanggal itu.

Batas pemeriksaan kode: yang diperiksa adalah metadata API, deskripsi,
lisensi, dan aktivitas commit tiap repo, bukan audit baris demi baris
seluruh codebase. Repo sebesar n8n dan Airflow tidak mungkin diaudit
penuh di satu sesi. Tidak ada kode mencurigakan yang ditemukan pada
metadata dan deskripsi yang diperiksa. Bila kamu memakai tool dari
repo ini di produksi, jalankan pemindai keamananmu sendiri sebelum
deploy.

## Catatan lisensi campuran dan non MIT

Empat repo tidak berlisensi MIT atau Apache, tetapi tetap dipakai
dengan cara menautkan saja tanpa menyalin kode, jadi tidak ada
kewajiban lisensi yang menular ke repo ini:

- `n8n-io/n8n`: API melaporkan NOASSERTION. Berkas `LICENSE.md` dicek
  lewat API contents pada 13 Des 2026 dan menyatakan Sustainable Use
  License untuk kode utama, dengan bagian enterprise di luar lisensi
  itu. Dipakai sebagai Sustainable Use License.
- `activepieces/activepieces`: API melaporkan NOASSERTION. Berkas
  `LICENSE` menyatakan bagian komunitas di luar folder enterprise
  memakai lisensi terbuka, sedangkan folder enterprise memakai lisensi
  sendiri. Dipakai sebagai lisensi campuran, hanya ditautkan.
- `windmill-labs/windmill`: API melaporkan NOASSERTION. Berkas
  `LICENSE` menyatakan kode memakai Apache License 2.0 atau AGPLv3,
  dengan fitur enterprise proprietary. Dipakai sebagai Apache-2.0 dan
  AGPL-3.0, hanya ditautkan.
- `inngest/inngest`: API melaporkan NOASSERTION. Berkas `LICENSE.md`
  berisi Server Side Public License 1.0. Dipakai sebagai SSPL-1.0,
  hanya ditautkan.

Catatan lisensi AGPL dan GPL: Firecrawl berlisensi AGPL-3.0 dan
Ansible berlisensi GPL-3.0. Repo ini hanya menautkan keduanya tanpa
menyalin kode, jadi tidak ada kewajiban lisensi yang menular ke repo
ini. Bila kamu memodifikasi salah satunya dan menjalankannya sebagai
layanan jaringan, baca kewajiban lisensinya dulu.

## Dibuang

| Calon sumber | Alasan |
|---|---|
| `microsoft/autogen` | Archived di GitHub, dicek 13 Des 2026. Diganti `openai/openai-agents-python` dan `google/adk-python`. |
| `adriangb/scrapegraphai` | 404 di API GitHub, repo tidak ditemukan pada 13 Des 2026. Diganti `adbar/trafilatura` dan `mendableai/firecrawl`. |
| `n8n-io/n8n-mcp` | 404 di API GitHub, repo resmi itu tidak ada. Diganti `czlonkowski/n8n-mcp`, server MCP komunitas berlisensi MIT. |

## Tabel skor

Skor 1 sampai 5 per kolom. Kolom: bintang dan aktivitas, lisensi,
bukti nyata, dokumentasi dan issue, hasil baca metadata.

| Sumber | Bintang dan aktivitas | Lisensi | Bukti nyata | Dokumentasi dan issue | Baca metadata | Skor total |
|---|---|---|---|---|---|---|
| `n8n-io/n8n` | 5 (213948 stars, push 12 Des 2026) | 4 (Sustainable Use, lihat catatan di atas) | 5 (otomasi workflow populer) | 5 | 5 | 24 |
| `czlonkowski/n8n-mcp` | 5 (23373 stars, push 11 Des 2026) | 5 (MIT) | 5 (MCP n8n komunitas) | 5 | 5 | 25 |
| `activepieces/activepieces` | 5 (26045 stars, push 12 Des 2026) | 4 (campuran, lihat catatan di atas) | 5 (alternatif n8n) | 5 | 5 | 24 |
| `windmill-labs/windmill` | 4 (19078 stars, push 12 Des 2026) | 4 (Apache dan AGPL, lihat catatan di atas) | 5 (workflow dan skrip) | 5 | 5 | 23 |
| `langchain-ai/langchain` | 5 (150707 stars, push 12 Des 2026) | 5 (MIT) | 5 (kerangka agen dan alat) | 5 | 5 | 25 |
| `langchain-ai/langgraph` | 5 (46231 stars, push 12 Des 2026) | 5 (MIT) | 5 (agen multi langkah sebagai graf) | 5 | 5 | 25 |
| `crewAIInc/crewAI` | 5 (61784 stars, push 12 Des 2026) | 5 (MIT) | 5 (agen tim dengan peran berbeda) | 5 | 5 | 25 |
| `huggingface/smolagents` | 5 (30792 stars, push 11 Des 2026) | 5 (Apache-2.0) | 5 (agen ringan berbasis kode) | 5 | 5 | 25 |
| `openai/openai-agents-python` | 5 (31168 stars, push 12 Des 2026) | 5 (MIT) | 5 (SDK agen OpenAI) | 5 | 5 | 25 |
| `google/adk-python` | 5 (22628 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (kit pengembangan agen Google) | 5 | 5 | 25 |
| `pydantic/pydantic-ai` | 5 (21666 stars, push 12 Des 2026) | 5 (MIT) | 5 (agen dengan validasi tipe) | 5 | 5 | 25 |
| `apache/airflow` | 5 (47907 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (orkestrasi tugas terjadwal) | 5 | 5 | 25 |
| `PrefectHQ/prefect` | 5 (24323 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (aliran kerja terjadwal) | 5 | 5 | 25 |
| `dagster-io/dagster` | 5 (16541 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (orkestrasi berbasis aset) | 5 | 5 | 25 |
| `triggerdotdev/trigger.dev` | 5 (16947 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (tugas latar terjadwal) | 5 | 5 | 25 |
| `temporalio/sdk-python` | 4 (1269 stars, push 12 Des 2026) | 5 (MIT) | 5 (workflow tahan gagal) | 5 | 5 | 24 |
| `inngest/inngest` | 4 (6124 stars, push 12 Des 2026) | 4 (SSPL-1.0, lihat catatan di atas) | 5 (fungsi tahan lama berbasis event) | 5 | 5 | 23 |
| `ansible/ansible` | 5 (71705 stars, push 11 Des 2026) | 4 (GPL-3.0, lihat catatan di atas) | 5 (otomasi banyak server) | 5 | 5 | 24 |
| `rundeck/rundeck` | 4 (6394 stars, push 11 Des 2026) | 5 (Apache-2.0) | 5 (otomasi operasi terjadwal) | 5 | 5 | 24 |
| `scrapy/scrapy` | 5 (65871 stars, push 3 Des 2026) | 5 (BSD-3-Clause) | 5 (scraping skala besar) | 5 | 5 | 25 |
| `adbar/trafilatura` | 4 (7330 stars, push 10 Des 2026) | 5 (Apache-2.0) | 5 (teks bersih dari HTML) | 5 | 5 | 24 |
| `mendableai/firecrawl` | 5 (219717 stars, push 12 Des 2026) | 4 (AGPL-3.0, lihat catatan di atas) | 5 (web menjadi Markdown) | 5 | 5 | 24 |
| `psf/requests` | 5 (54830 stars, push 7 Des 2026) | 5 (Apache-2.0) | 5 (klien HTTP standar Python) | 5 | 5 | 25 |
| `encode/httpx` | 5 (16078 stars, push 26 Nov 2026) | 5 (BSD-3-Clause) | 5 (klien HTTP sinkron dan async) | 5 | 5 | 25 |
| `microsoft/playwright` | 5 (102385 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (browser otomatis untuk halaman JS) | 5 | 5 | 25 |
| `jd/tenacity` | 4 (8848 stars, push 1 Des 2026) | 5 (Apache-2.0) | 5 (retry dengan jeda membesar) | 5 | 5 | 24 |

## Commit terpin

Commit HEAD branch default pada 13 Des 2026, diambil lewat API GitHub:

| Repo | Commit | Tanggal |
|---|---|---|
| `n8n-io/n8n` | `306b2f2e34db` | 12 Des 2026 |
| `czlonkowski/n8n-mcp` | `e3e70ba11af4` | 11 Des 2026 |
| `activepieces/activepieces` | `08639fbf140b` | 12 Des 2026 |
| `windmill-labs/windmill` | `77575c878ba5` | 12 Des 2026 |
| `langchain-ai/langchain` | `f2904444fb3c` | 12 Des 2026 |
| `langchain-ai/langgraph` | `288f4046d72b` | 12 Des 2026 |
| `crewAIInc/crewAI` | `a3bed5bab0c9` | 12 Des 2026 |
| `huggingface/smolagents` | `cc4678498680` | 11 Des 2026 |
| `openai/openai-agents-python` | `497e4a911ae9` | 12 Des 2026 |
| `google/adk-python` | `1ae8dd33ed91` | 12 Des 2026 |
| `pydantic/pydantic-ai` | `14fe0e18a7ab` | 12 Des 2026 |
| `apache/airflow` | `16451559f944` | 12 Des 2026 |
| `PrefectHQ/prefect` | `d205e38bcb06` | 11 Des 2026 |
| `dagster-io/dagster` | `d30dd5014e18` | 12 Des 2026 |
| `triggerdotdev/trigger.dev` | `13adb6cf6fbe` | 12 Des 2026 |
| `temporalio/sdk-python` | `4cfe7c3f7700` | 11 Des 2026 |
| `inngest/inngest` | `ca93f16cb7b7` | 12 Des 2026 |
| `ansible/ansible` | `22fb71e03799` | 11 Des 2026 |
| `rundeck/rundeck` | `b0b49086b8a4` | 11 Des 2026 |
| `scrapy/scrapy` | `d890731bd74d` | 3 Des 2026 |
| `adbar/trafilatura` | `16b6fdf4a27a` | 10 Des 2026 |
| `mendableai/firecrawl` | `97f726cb4723` | 11 Des 2026 |
| `psf/requests` | `76dfda3dbbe3` | 3 Des 2026 |
| `encode/httpx` | `e347fb5e93b9` | 26 Nov 2026 |
| `microsoft/playwright` | `dcbcc870499b` | 12 Des 2026 |
| `jd/tenacity` | `72a0d432ffbd` | 1 Des 2026 |
