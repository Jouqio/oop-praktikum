"""Latihan 3 - Duck typing: Laptop dan Smartphone dengan nyalakan()."""


class Laptop:
    """Laptop dengan method nyalakan()."""

    def __init__(self, merk: str) -> None:
        """Inisialisasi merk laptop."""
        self.merk = merk

    def nyalakan(self) -> str:
        """Kembalikan proses menyalakan laptop."""
        return f"Laptop {self.merk} menyala, BIOS dimuat, masuk Windows"


class Smartphone:
    """Smartphone dengan method nyalakan(); tidak mewarisi Laptop."""

    def __init__(self, merk: str) -> None:
        """Inisialisasi merk smartphone."""
        self.merk = merk

    def nyalakan(self) -> str:
        """Kembalikan proses menyalakan smartphone."""
        return f"Smartphone {self.merk} menyala, logo muncul, masuk Android"


class Kalkulator:
    """Objek pembanding yang tidak memiliki method nyalakan()."""


def tes_nyala(obj) -> None:
    """Panggil nyalakan() tanpa memeriksa tipe class objek."""
    print(obj.nyalakan())


if __name__ == "__main__":
    print("=" * 66)
    print("LATIHAN 3 - DUCK TYPING LAPTOP DAN SMARTPHONE".center(66))
    print("=" * 66)

    laptop = Laptop("ASUS")
    hp = Smartphone("Samsung")

    print("[ 1. tes_nyala() untuk dua objek berbeda ]")
    tes_nyala(laptop)
    tes_nyala(hp)

    print("\n[ 2. Kedua class tidak berhubungan pewarisan ]")
    print(f"issubclass(Smartphone, Laptop) : "
          f"{issubclass(Smartphone, Laptop)}")
    print(f"Induk Laptop     : {Laptop.__bases__[0].__name__}")
    print(f"Induk Smartphone : {Smartphone.__bases__[0].__name__}")

    print("\n[ 3. Objek tanpa method nyalakan() ]")
    try:
        tes_nyala(Kalkulator())
    except AttributeError:
        print("Kalkulator ditolak: tidak memiliki method nyalakan()")
    print("=" * 66)
