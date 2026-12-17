import { describe, it, expect } from "vitest";
import { tambah, diskon } from "./kalkulator.js";

describe("tambah", () => {
  it("menjumlah dua angka positif", () => {
    expect(tambah(2, 3)).toBe(5);
  });

  it("menangani nol dan negatif", () => {
    expect(tambah(0, 0)).toBe(0);
    expect(tambah(-1, 1)).toBe(0);
  });
});

describe("diskon", () => {
  it("diskon sepuluh persen", () => {
    expect(diskon(100000, 10)).toBe(90000);
  });

  it("menolak harga negatif", () => {
    expect(() => diskon(-1000, 10)).toThrow("harga tidak boleh negatif");
  });

  it("menolak persen di luar rentang", () => {
    expect(() => diskon(10000, 101)).toThrow();
  });
});
