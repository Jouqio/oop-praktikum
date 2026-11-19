"""Latihan 1b - Pendekatan OOP: data dan perilaku dibungkus dalam class."""


class Persegi:
    """Bangun datar persegi."""

    def __init__(self, sisi: float) -> None:
        """Simpan sisi persegi sebagai instance attribute."""
        if sisi <= 0:
            raise ValueError("Sisi harus lebih besar dari 0.")
        self.sisi = sisi

    def hitung_luas(self) -> float:
        """Hitung luas persegi."""
        return self.sisi * self.sisi

    def hitung_keliling(self) -> float:
        """Hitung keliling persegi."""
        return 4 * self.sisi


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 1b - PENDEKATAN OOP".center(50))
    print("=" * 50)

    persegi = Persegi(5)
    print(f"Sisi persegi     : {persegi.sisi}")
    print(f"Luas persegi     : {persegi.hitung_luas()}")
    print(f"Keliling persegi : {persegi.hitung_keliling()}")
    print("-" * 50)
    print("Catatan: data 'sisi' disimpan di dalam object, method")
    print("cukup memakai self.sisi tanpa parameter tambahan.")
    print("=" * 50)
