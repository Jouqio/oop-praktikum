"""Latihan 1 - Contoh modul: single inheritance Kendaraan dan Mobil."""


class Kendaraan:
    """Class induk (superclass) kendaraan."""

    def __init__(self, merk: str, tahun: int) -> None:
        """Inisialisasi merk dan tahun kendaraan."""
        self.merk = merk
        self.tahun = tahun

    def info(self) -> str:
        """Kembalikan informasi kendaraan."""
        return f"Kendaraan: {self.merk} ({self.tahun})"


class Mobil(Kendaraan):
    """Class turunan (subclass) yang mewarisi Kendaraan."""

    def __init__(self, merk: str, tahun: int, jumlah_pintu: int) -> None:
        """Panggil constructor induk lalu tambah atribut jumlah_pintu."""
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info(self) -> str:
        """Override method info() milik Kendaraan."""
        return (f"Mobil: {self.merk}, {self.jumlah_pintu} pintu "
                f"({self.tahun})")


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 1 - CONTOH SINGLE INHERITANCE".center(50))
    print("=" * 50)

    k = Kendaraan("Yamaha", 2020)
    m = Mobil("Toyota", 2022, 4)

    print(k.info())
    print(m.info())
    print("=" * 50)
