---
name: workflow-agent
description: "Merancang agen yang menjalankan tugas berurutan: rencana tertulis, alat yang jelas batasnya, verifikasi hasil tiap langkah, dan laporan akhir. Pakai saat pengguna minta tugas multi langkah yang dikerjakan agen, bukan satu perintah sekali jalan."
---

# Workflow Agent

Sumber: `langchain-ai/langgraph` (MIT, commit `288f4046d72b`), `crewAIInc/crewAI` (MIT, commit `a3bed5bab0c9`), `huggingface/smolagents` (Apache-2.0, commit `cc4678498680`), `openai/openai-agents-python` (MIT, commit `497e4a911ae9`), `google/adk-python` (Apache-2.0, commit `1ae8dd33ed91`), `pydantic/pydantic-ai` (MIT, commit `14fe0e18a7ab`), `langchain-ai/langchain` (MIT, commit `f2904444fb3c`). Detail skor ada di `CURATION.md`.

## 1. Tulis rencana sebelum agen berjalan

Rencana adalah daftar langkah bernomor dengan hasil yang diharapkan tiap langkah. Contoh tugas "rapikan laporan bulanan": langkah 1 baca berkas sumber, langkah 2 hitung total, langkah 3 tulis ringkasan, langkah 4 verifikasi angka ringkasan sama dengan angka sumber. Agen yang tidak punya rencana tertulis akan mengarang langkah di tengah jalan dan hasilnya sulit diaudit.

## 2. Satu alat, satu tugas, batas yang jelas

Tiap alat hanya boleh melakukan satu hal dan namanya menjelaskan hal itu, misalnya `baca_berkas` atau `jumlahkan_kolom`. Alat tidak boleh menghapus data, mengirim data keluar, atau mengubah layanan luar kecuali itu memang tugasnya dan sudah disetujui pengguna. Daftar alat ditulis di rencana, dan agen tidak boleh memakai alat di luar daftar itu.

## 3. Verifikasi hasil tiap langkah, bukan hanya di akhir

Setelah tiap langkah, agen memeriksa hasilnya dengan cara yang independen dari cara menghasilkannya. Contoh: total yang dihitung dari ringkasan dibandingkan ulang dengan total yang dihitung langsung dari berkas sumber. Bila tidak cocok, langkah itu diulang atau dilaporkan gagal, bukan dilanjutkan. Contoh nyata di repo ini, `examples/workflow-agent/agent.py`: agen membaca berkas tugas, menjumlahkan angka, lalu memverifikasi total dengan penjumlahan ulang sebelum menulis laporan. Hasil tesnya ada di `TESTED.md`.

## 4. Berhenti saat ragu, laporkan saat gagal

Agen berhenti dan melapor bila datanya tidak ada, alatnya gagal dua kali, atau hasilnya tidak lolos verifikasi. Laporan gagal berisi langkah terakhir yang berhasil, apa yang dicoba, dan apa yang dibutuhkan dari pengguna. Agen tidak boleh mengarang data pengganti agar laporan terlihat selesai.

## 5. Pilih kerangka sesuai ukuran tugas

- Tugas kecil dengan alat Python biasa: tulis loop rencana alat verifikasi sendiri seperti contoh di repo ini, tanpa kerangka berat.
- Tugas berurutan dengan cabang dan state: LangGraph, graf langkahnya eksplisit dan bisa dilanjutkan dari tengah.
- Tugas tim dengan peran berbeda: CrewAI, tiap agen punya peran, misalnya peneliti dan penulis.
- Agen ringan berbasis kode Python: smolagents, agen menulis dan menjalankan kode alatnya sendiri.
- Agen dengan validasi tipe yang ketat: Pydantic AI atau Google ADK, outputnya terstruktur dan bisa diperiksa skema.
- Agen di ekosistem OpenAI: OpenAI Agents SDK.

## 6. Batas alat

Semua kerangka di atas masih `untested` di VM ini karena butuh kunci API model dan pemasangan dependensi. Yang teruji jalan adalah contoh agen pustaka standar di `examples/workflow-agent/agent.py`, tanpa panggilan model sama sekali. LangChain hanya dipakai sebagai referensi pola alat, bukan sebagai dependensi contoh.
