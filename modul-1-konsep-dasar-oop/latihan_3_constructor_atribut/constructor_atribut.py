"""Latihan 3 - Contoh modul: class Buku dengan class dan instance attribute."""


class Buku:
    """Buku koleksi perpustakaan."""

    # Class attribute
    perpustakaan = "Perpustakaan STITEK"

    def __init__(self, judul: str, penulis: str, tahun: int) -> None:
        """Constructor: isi instance attribute judul, penulis, dan tahun."""
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info_buku(self) -> str:
        """Kembalikan ringkasan informasi buku."""
        return f"Buku {self.judul} oleh {self.penulis} ({self.tahun})"


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 3 - CONTOH CONSTRUCTOR & ATRIBUT".center(50))
    print("=" * 50)

    buku1 = Buku("Pemrograman Python", "John Doe", 2023)
    buku2 = Buku("Struktur Data", "Jane Doe", 2022)

    print(buku1.info_buku())
    print(buku2.info_buku())
    print(f"Lokasi: {Buku.perpustakaan}")
    print("=" * 50)
