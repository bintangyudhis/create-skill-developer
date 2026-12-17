"""Unit test contoh untuk kalkulator.py.

Pola yang dipakai: arrange, act, assert. Satu tes hanya membuktikan
satu perilaku. Mock dipakai hanya pada batas luar (HTTP), bukan pada
kode yang sedang dites.
"""

import pytest

from kalkulator import (
    KursClient,
    bagi,
    diskon,
    harga_setelah_pajak,
    konversi_usd_ke_idr,
    tambah,
)


def test_tambah_dua_angka_positif():
    # Arrange
    a, b = 2, 3
    # Act
    hasil = tambah(a, b)
    # Assert
    assert hasil == 5


@pytest.mark.parametrize("a,b,hasil", [(0, 0, 0), (-1, 1, 0), (10, -4, 6)])
def test_tambah_kasus_batas(a, b, hasil):
    assert tambah(a, b) == hasil


def test_bagi_hasil_desimal():
    assert bagi(7, 2) == 3.5


def test_bagi_nol_melempar_error():
    with pytest.raises(ZeroDivisionError, match="pembagi tidak boleh nol"):
        bagi(10, 0)


def test_diskon_sepuluh_persen():
    assert diskon(100000, 10) == 90000


def test_diskon_nol_dan_seratus_persen():
    assert diskon(50000, 0) == 50000
    assert diskon(50000, 100) == 0


def test_diskon_harga_negatif_ditolak():
    with pytest.raises(ValueError, match="harga tidak boleh negatif"):
        diskon(-1000, 10)


def test_diskon_persen_di_luar_rentang_ditolak():
    with pytest.raises(ValueError):
        diskon(10000, 101)


def test_harga_setelah_pajak_sebelas_persen():
    assert harga_setelah_pajak(100000, 0.11) == 111000


def test_konversi_usd_memakai_mock_http():
    # Arrange: HTTP palsu, tidak ada panggilan jaringan sungguhan.
    def http_get_palsu(url):
        assert url == "https://contoh.invalid/kurs/usd"
        return {"usd_ke_idr": 16000}

    client = KursClient(http_get_palsu)
    # Act
    hasil = konversi_usd_ke_idr(10, client)
    # Assert
    assert hasil == 160000


def test_konversi_usd_jumlah_negatif_ditolak_tanpa_http():
    # Arrange: HTTP yang meledak bila dipanggil, membuktikan validasi
    # jalan sebelum panggilan luar.
    def http_get_palsu(url):
        raise AssertionError("HTTP tidak boleh dipanggil")

    client = KursClient(http_get_palsu)
    # Act dan assert
    with pytest.raises(ValueError, match="jumlah tidak boleh negatif"):
        konversi_usd_ke_idr(-5, client)
