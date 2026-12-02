"""Latihan 4 - Contoh modul: composition Mobil memiliki Mesin."""


class Mesin:
    """Komponen mesin."""

    def __init__(self, jenis: str) -> None:
        """Inisialisasi jenis mesin."""
        self.jenis = jenis

    def hidupkan(self) -> str:
        """Kembalikan status mesin hidup."""
        return f"Mesin {self.jenis} hidup"


class Mobil:
    """Mobil yang memiliki objek Mesin sebagai atribut."""

    def __init__(self, merk: str, mesin: Mesin) -> None:
        """Inisialisasi merk dan mesin mobil."""
        self.merk = merk
        self.mesin = mesin  # Composition

    def info(self) -> str:
        """Kembalikan info mobil beserta status mesinnya."""
        return f"Mobil {self.merk} dengan {self.mesin.hidupkan()}"


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 4 - CONTOH COMPOSITION".center(50))
    print("=" * 50)

    mesin = Mesin("Bensin")
    mobil = Mobil("Honda", mesin)

    print(mobil.info())
    print("=" * 50)
