"""Latihan 1 - Abstraction dengan abstract class Bentuk (modul abc)."""

import math
from abc import ABC, abstractmethod


class Bentuk(ABC):
    """Abstract class: setiap bentuk wajib punya luas() dan keliling()."""

    @abstractmethod
    def luas(self) -> float:
        """Hitung luas bentuk."""

    @abstractmethod
    def keliling(self) -> float:
        """Hitung keliling bentuk."""


class Lingkaran(Bentuk):
    """Lingkaran dengan jari-jari."""

    def __init__(self, jari_jari: float) -> None:
        """Inisialisasi jari-jari lingkaran."""
        self.jari_jari = jari_jari

    def luas(self) -> float:
        """Luas lingkaran = pi x r^2."""
        return math.pi * (self.jari_jari ** 2)

    def keliling(self) -> float:
        """Keliling lingkaran = 2 x pi x r."""
        return 2 * math.pi * self.jari_jari


class PersegiPanjang(Bentuk):
    """Persegi panjang dengan panjang, lebar, dan warna."""

    def __init__(self, panjang: float, lebar: float,
                 warna: str = "Putih") -> None:
        """Inisialisasi panjang, lebar, dan warna (default Putih)."""
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna

    def luas(self) -> float:
        """Luas persegi panjang = panjang x lebar."""
        return self.panjang * self.lebar

    def keliling(self) -> float:
        """Keliling persegi panjang = 2 x (panjang + lebar)."""
        return 2 * (self.panjang + self.lebar)

    def info(self) -> str:
        """Kembalikan informasi persegi panjang beserta warnanya."""
        return (f"Persegi Panjang {self.panjang} x {self.lebar}, "
                f"warna {self.warna}, luas {self.luas()}, "
                f"keliling {self.keliling()}")


class Persegi(Bentuk):
    """Persegi dengan atribut sisi."""

    def __init__(self, sisi: float) -> None:
        """Inisialisasi sisi persegi."""
        self.sisi = sisi

    def luas(self) -> float:
        """Luas persegi = sisi x sisi."""
        return self.sisi * self.sisi

    def keliling(self) -> float:
        """Keliling persegi = 4 x sisi."""
        return 4 * self.sisi


if __name__ == "__main__":
    print("=" * 66)
    print("LATIHAN 1 - ABSTRACTION".center(66))
    print("=" * 66)

    print("[ 1. Contoh kode dari modul ]")
    l = Lingkaran(5)  # noqa: E741 (nama variabel mengikuti modul)
    p = PersegiPanjang(4, 3)
    print(f"Luas Lingkaran: {l.luas():.2f}")
    print(f"Keliling Lingkaran: {l.keliling():.2f}")
    print(f"Luas Persegi Panjang: {p.luas()}")
    print(f"Keliling Persegi Panjang: {p.keliling()}")

    print("\n[ 2. Class Persegi ]")
    persegi = Persegi(6)
    print(f"Luas Persegi: {persegi.luas()}")
    print(f"Keliling Persegi: {persegi.keliling()}")

    print("\n[ 3. PersegiPanjang dengan parameter warna ]")
    pp_biru = PersegiPanjang(8, 5, "Biru")
    print(p.info())
    print(pp_biru.info())

    print("\n[ 4. Abstract class tidak bisa diinstansiasi ]")
    try:
        Bentuk()  # type: ignore[abstract]
    except TypeError:
        print("Bentuk() ditolak: TypeError, luas() dan keliling() masih")
        print("abstract sehingga Bentuk tidak bisa dibuat objeknya.")
    print("=" * 66)
