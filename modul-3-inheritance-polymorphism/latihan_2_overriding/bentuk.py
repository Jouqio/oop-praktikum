"""Latihan 2 - Class Bentuk, Persegi, dan Lingkaran (method overriding)."""

import math


class Bentuk:
    """Class induk bangun datar."""

    nama = "Bentuk"

    def luas(self) -> float:
        """Luas bentuk umum belum diketahui, jadi bernilai 0."""
        return 0


class Persegi(Bentuk):
    """Persegi meng-override luas() menjadi sisi x sisi."""

    nama = "Persegi"

    def __init__(self, sisi: float) -> None:
        """Inisialisasi sisi persegi."""
        if sisi <= 0:
            raise ValueError("Sisi harus lebih dari 0.")
        self.sisi = sisi

    def luas(self) -> float:
        """Hitung luas persegi."""
        return self.sisi * self.sisi


class Lingkaran(Bentuk):
    """Lingkaran meng-override luas() menjadi pi x r x r."""

    nama = "Lingkaran"

    def __init__(self, jari_jari: float) -> None:
        """Inisialisasi jari-jari lingkaran."""
        if jari_jari <= 0:
            raise ValueError("Jari-jari harus lebih dari 0.")
        self.jari_jari = jari_jari

    def luas(self) -> float:
        """Hitung luas lingkaran."""
        return math.pi * self.jari_jari ** 2


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 2 - CLASS BENTUK (OVERRIDING)".center(50))
    print("=" * 50)

    bentuk = Bentuk()
    persegi = Persegi(4)
    lingkaran = Lingkaran(7)

    print("[ 1. Pemanggilan luas() dari masing-masing objek ]")
    print(f"bentuk.luas()    = {bentuk.luas()}")
    print(f"persegi.luas()   = {persegi.luas()}")
    print(f"lingkaran.luas() = {lingkaran.luas():.2f}")

    print("\n[ 2. Polymorphism: satu perulangan untuk semua bentuk ]")
    for b in [bentuk, persegi, lingkaran, Persegi(2.5), Lingkaran(3)]:
        print(f"{b.nama:<10} -> luas = {b.luas():>8.2f}")

    print("\n[ 3. Validasi ]")
    try:
        Lingkaran(-3)
    except ValueError as error:
        print(f"Lingkaran(-3) ditolak: {error}")
    print("=" * 50)
