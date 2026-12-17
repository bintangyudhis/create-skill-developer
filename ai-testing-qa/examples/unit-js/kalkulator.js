export function tambah(a, b) {
  return a + b;
}

export function diskon(harga, persen) {
  if (harga < 0) throw new Error("harga tidak boleh negatif");
  if (persen < 0 || persen > 100) throw new Error("persen harus 0 sampai 100");
  return (harga * (100 - persen)) / 100;
}
