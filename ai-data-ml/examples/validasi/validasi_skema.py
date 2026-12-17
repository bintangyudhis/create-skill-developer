"""Validasi skema data penjualan dengan Pydantic.

Tiap baris CSV diperiksa tipenya dan aturannya: tanggal harus tanggal valid,
jumlah harus bilangan bulat di atas nol, harga satuan harus angka di atas nol.
Baris yang gagal dicatat beserta alasannya, tidak langsung dibuang diam-diam.

Jalankan dari root repo:

    python3 examples/validasi/validasi_skema.py

Keluaran: jumlah baris valid dan tidak valid, plus daftar baris yang gagal.
"""

import csv
import os
from datetime import date

from pydantic import BaseModel, ValidationError, field_validator


class BarisPenjualan(BaseModel):
    tanggal: date
    produk: str
    kategori: str
    jumlah: int
    harga_satuan: float
    toko: str

    @field_validator("jumlah")
    @classmethod
    def jumlah_positif(cls, nilai):
        if nilai <= 0:
            raise ValueError("jumlah harus di atas nol")
        return nilai

    @field_validator("harga_satuan")
    @classmethod
    def harga_positif(cls, nilai):
        if nilai <= 0:
            raise ValueError("harga satuan harus di atas nol")
        return nilai

    @field_validator("produk", "kategori", "toko")
    @classmethod
    def teks_tidak_kosong(cls, nilai):
        if not nilai.strip():
            raise ValueError("teks tidak boleh kosong")
        return nilai.strip()


def main():
    masuk = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
        "examples",
        "data",
        "contoh-penjualan.csv",
    )
    valid = 0
    gagal = []
    with open(masuk, newline="", encoding="utf-8") as f:
        for nomor, baris in enumerate(csv.DictReader(f), start=2):
            try:
                BarisPenjualan.model_validate(baris)
                valid += 1
            except ValidationError as err:
                alasan = ", ".join(
                    f"{e['loc'][0]}: {e['msg']}" for e in err.errors()
                )
                gagal.append((nomor, alasan))
    print(f"Baris valid: {valid}")
    print(f"Baris tidak valid: {len(gagal)}")
    for nomor, alasan in gagal:
        print(f"Baris {nomor}: {alasan}")


if __name__ == "__main__":
    main()
