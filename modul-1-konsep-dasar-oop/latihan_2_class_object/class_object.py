"""Latihan 2 - Contoh modul: class Mahasiswa dan pembuatan object."""


class Mahasiswa:
    """Mahasiswa dengan nama dan NIM."""

    def __init__(self, nama: str, nim: str) -> None:
        """Inisialisasi nama dan NIM mahasiswa."""
        self.nama = nama
        self.nim = nim

    def perkenalan(self) -> str:
        """Kembalikan kalimat perkenalan."""
        return f"Halo, saya {self.nama} dengan NIM {self.nim}"


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 2 - CONTOH CLASS DAN OBJECT".center(50))
    print("=" * 50)

    mhs1 = Mahasiswa("Budi Santoso", "TI001")
    mhs2 = Mahasiswa("Siti Aminah", "TI002")

    print(mhs1.perkenalan())
    print(mhs2.perkenalan())
    print("=" * 50)
