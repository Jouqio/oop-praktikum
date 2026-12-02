"""Latihan 3 - Contoh modul: duck typing pada Burung dan Pesawat."""


class Burung:
    """Burung yang bisa terbang."""

    def terbang(self) -> str:
        """Kembalikan aksi terbang burung."""
        return "Burung terbang tinggi"


class Pesawat:
    """Pesawat yang bisa terbang."""

    def terbang(self) -> str:
        """Kembalikan aksi terbang pesawat."""
        return "Pesawat lepas landas"


def uji_terbang(obj) -> None:
    """Panggil terbang() pada objek apa pun yang memilikinya."""
    print(obj.terbang())


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 3 - CONTOH DUCK TYPING".center(50))
    print("=" * 50)

    # Duck typing dalam aksi
    b = Burung()
    p = Pesawat()

    uji_terbang(b)
    uji_terbang(p)
    print("=" * 50)
