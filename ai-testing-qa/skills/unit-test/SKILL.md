---
name: unit-test
description: "Menulis unit test yang baik dengan pytest, Vitest, atau Jest: nama tes yang jelas, pola arrange-act-assert, mock secukupnya, dan parametrize untuk kasus batas. Pakai saat pengguna minta unit test untuk fungsi atau modul, perbaikan tes yang rapuh, atau penjelasan cara mengetes kode."
---

# Unit Test

Sumber: `pytest-dev/pytest` (MIT, commit `31c93e405dc6`), `vitest-dev/vitest` (MIT, commit `6b747fc286a2`), `jestjs/jest` (MIT, commit `a47fa649a8f2`). Detail skor ada di `CURATION.md`.

## 1. Satu tes membuktikan satu perilaku

Nama tes memakai kalimat perilaku, bukan nama fungsi. `test_diskon_harga_negatif_ditolak` lebih jelas daripada `test_diskon_2`. Bila tes gagal, nama itu langsung memberi tahu perilaku apa yang rusak tanpa membuka isi tes.

Contoh nyata dari repo ini, `examples/unit-python/test_kalkulator.py`, 13 tes lolos:

```python
def test_diskon_harga_negatif_ditolak():
    with pytest.raises(ValueError, match="harga tidak boleh negatif"):
        diskon(-1000, 10)
```

## 2. Pola arrange, act, assert

Tiap tes punya tiga bagian yang terlihat: siapkan data, panggil kode, periksa hasil. Bila arrange lebih panjang dari act dan assert digabung, itu tanda kode yang dites terlalu sulit dipakai dan perlu disederhanakan dulu.

```python
def test_tambah_dua_angka_positif():
    # Arrange
    a, b = 2, 3
    # Act
    hasil = tambah(a, b)
    # Assert
    assert hasil == 5
```

## 3. Kasus batas memakai parametrize, bukan salin tempel

Satu tes yang sama dijalankan untuk banyak masukan. Tiga kasus di bawah ini satu tes, bukan tiga tes yang isinya sama.

```python
@pytest.mark.parametrize("a,b,hasil", [(0, 0, 0), (-1, 1, 0), (10, -4, 6)])
def test_tambah_kasus_batas(a, b, hasil):
    assert tambah(a, b) == hasil
```

Di Vitest, pola yang sama memakai `it.each`. Contoh nyata di `examples/unit-js/kalkulator.test.js`, 5 tes lolos dengan Vitest 5.1.2:

```js
import { describe, it, expect } from "vitest";
import { tambah, diskon } from "./kalkulator.js";

describe("diskon", () => {
  it("menolak harga negatif", () => {
    expect(() => diskon(-1000, 10)).toThrow("harga tidak boleh negatif");
  });
});
```

Di Jest, sintaksnya sama dengan Vitest untuk kasus ini, karena Vitest meniru API Jest. Bedanya, Jest memakai runner sendiri dan konfigurasi `jest.config.js`, Vitest memakai Vite dan jalan lebih cepat pada proyek Vite.

## 4. Mock hanya pada batas luar

Mock dipakai untuk HTTP, database, jam, dan angka acak. Jangan mock fungsi yang sedang dites, karena tes itu lalu hanya membuktikan mocknya sendiri. Contoh nyata dari repo ini:

```python
def test_konversi_usd_memakai_mock_http():
    def http_get_palsu(url):
        assert url == "https://contoh.invalid/kurs/usd"
        return {"usd_ke_idr": 16000}

    client = KursClient(http_get_palsu)
    assert konversi_usd_ke_idr(10, client) == 160000
```

Tes pendamping membuktikan validasi jalan sebelum panggilan luar: HTTP palsu yang meledak bila dipanggil tidak pernah dipanggil saat jumlah negatif.

## 5. Tes error sama pentingnya dengan tes sukses

Tiap pengecualian yang dilempar kode harus punya satu tes yang memastikannya dilempar dengan pesan yang benar. Tes `test_bagi_nol_melempar_error` memakai `pytest.raises` dengan `match` pada pesan, jadi perubahan pesan yang tidak sengaja akan ketahuan.

## 6. Menjalankan tes

```bash
python3 -m pytest -q examples/unit-python/test_kalkulator.py
```

Hasil yang benar: 13 passed. Untuk JavaScript, dari folder `examples/unit-js`:

```bash
npx vitest run
```

Hasil yang benar: 5 passed. Catatan: `npm install` gagal di VM ini, lihat `TESTED.md`, tapi `npx vitest run` lolos memakai Vitest dari cache npx.

## 7. Tanda unit test yang buruk

- Nama tes tidak menjelaskan perilaku yang dites.
- Satu tes memeriksa lima hal sekaligus, jadi gagalnya tidak memberi tahu yang mana.
- Mock dipakai untuk fungsi internal, jadi refactor kecil memecahkan tes padahal perilaku tidak berubah.
- Tes memakai waktu tidur (`sleep`) atau menunggu jaringan, jadi lambat dan rapuh.
- Tes menulis ke database atau berkas sungguhan tanpa dibersihkan lagi.
