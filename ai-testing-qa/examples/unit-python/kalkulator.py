"""Kalkulator sederhana untuk contoh unit test.

Dipakai oleh examples/unit-python/test_kalkulator.py.
Tidak ada dependensi luar, jadi tesnya jalan di mana saja.
"""


def tambah(a, b):
    return a + b


def bagi(a, b):
    if b == 0:
        raise ZeroDivisionError("pembagi tidak boleh nol")
    return a / b


def diskon(harga, persen):
    if harga < 0:
        raise ValueError("harga tidak boleh negatif")
    if not 0 <= persen <= 100:
        raise ValueError("persen harus 0 sampai 100")
    return harga * (100 - persen) / 100


def harga_setelah_pajak(harga, tarif_pajak):
    """Harga akhir setelah pajak, dibulatkan ke rupiah terdekat."""
    return round(harga * (1 + tarif_pajak))


class KursClient:
    """Klien kurs yang di tes di mock, bukan dipanggil sungguhan."""

    def __init__(self, http_get):
        self.http_get = http_get

    def kurs_usd_ke_idr(self):
        data = self.http_get("https://contoh.invalid/kurs/usd")
        return data["usd_ke_idr"]


def konversi_usd_ke_idr(jumlah_usd, client):
    if jumlah_usd < 0:
        raise ValueError("jumlah tidak boleh negatif")
    return jumlah_usd * client.kurs_usd_ke_idr()
