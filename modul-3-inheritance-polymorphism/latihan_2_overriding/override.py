"""Latihan 2 - Contoh modul: method overriding pada class Hewan."""


class Hewan:
    """Class induk hewan."""

    def bersuara(self) -> str:
        """Suara umum hewan."""
        return "Hewan bersuara"


class Kucing(Hewan):
    """Kucing meng-override bersuara()."""

    def bersuara(self) -> str:
        """Suara kucing."""
        return "Meow!"


class Anjing(Hewan):
    """Anjing meng-override bersuara()."""

    def bersuara(self) -> str:
        """Suara anjing."""
        return "Woof!"


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 2 - CONTOH METHOD OVERRIDING".center(50))
    print("=" * 50)

    # Polymorphism dalam aksi
    hewan_list = [Hewan(), Kucing(), Anjing()]

    for h in hewan_list:
        print(h.bersuara())
    print("=" * 50)
