# Playwright MCP

Server MCP resmi untuk Playwright, dari `microsoft/playwright-mcp` (Apache-2.0, commit `0b105c561e98`, 40949 stars, push 11 Des 2026). Server ini memberi agen coding kemampuan memakai browser lewat Playwright: membuka halaman, mengklik, mengisi form, mengambil snapshot aksesibilitas, dan menjalankan tes e2e, tanpa menulis skrip dulu.

## Pasang

```bash
claude mcp add playwright -- npx @playwright/mcp@latest
```

Perintah di atas masih `untested`, lihat `TESTED.md`. Perintah ini memakai npx, jadi Node.js harus sudah terpasang. Bila memakai server MCP lain, lihat `skills/e2e-test/SKILL.md` untuk pola selektor yang dipakai server ini.

## Pakai

Setelah terpasang, agen bisa diminta langsung dengan bahasa biasa, contohnya: buka halaman login, isi email dan kata sandi, klik masuk, dan laporkan pesan yang muncul. Server memakai browser sungguhan, jadi hasil yang dilaporkan adalah hasil dari browser, bukan tebakan.

## Batas

- Hanya dipakai pada aplikasi dan halaman milik sendiri atau yang mengizinkan pengujian. Jangan dipakai untuk mengotomasi layanan orang lain tanpa izin.
- Server ini menjalankan browser, jadi butuh sumber daya lebih besar daripada MCP yang hanya membaca berkas. Jangan jalankan banyak sesi browser sekaligus di mesin kecil.
- Hasil snapshot aksesibilitas bergantung pada struktur halaman. Bila halaman tidak punya label dan role yang benar, agen akan kesulitan menemukan elemen, dan itu pertanda halaman perlu diperbaiki aksesibilitasnya, bukan pertanda servernya rusak.
