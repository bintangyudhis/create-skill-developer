# Runbook Incident Response

Salin file ini per incident dan isi tiap bagian.

## Ringkasan

- Nama incident:
- Tanggal dan jam mulai:
- Penangan:
- Status: sedang ditangani / dipulihkan / selesai

## Gejala awal

Tulis apa yang terlihat pertama kali dan dari mana info itu datang.

## Fase 1. Batasi kerusakan

- [ ] Akses yang bocor dicabut, token dan kunci di-revoke.
- [ ] Kata sandi akun yang kena direset, sesi aktif dimatikan.
- [ ] Sumber serangan diblokir atau endpoint dimatikan sementara.
- [ ] Log dan bukti disimpan, belum ada yang dihapus.

Catatan tindakan dengan jam:

## Fase 2. Bukti

- Log yang disimpan:
- Endpoint dan ID yang dipakai penyerang:
- Data yang dibaca atau diubah:
- Jumlah akun yang kena:

## Fase 3. Pemulihan

- [ ] Perbaikan darurat diterapkan dan diuji di staging.
- [ ] Deploy ke produksi selesai, jam:
- [ ] Log dipantau 24 jam setelah pemulihan.

## Fase 4. Akar masalah

Akar masalah dalam satu kalimat:

Perbaikan kode dan tes regresi:

Perubahan proses:

## Fase 5. Pemberitahuan

- [ ] Pengguna yang kena diberi tahu.
- [ ] Kewajiban hukum atau kontrak dipenuhi.
- [ ] Laporan akhir ditulis.

## Pelajaran

Tiga hal yang akan diubah supaya incident yang sama tidak terulang:
1.
2.
3.
