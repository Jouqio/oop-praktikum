"""Latihan 1 - List of objects Buku dan pencarian berdasarkan penulis."""


class Buku:
    """Buku dengan judul, penulis, dan tahun terbit."""

    def __init__(self, judul: str, penulis: str, tahun: int) -> None:
        """Inisialisasi data buku."""
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self) -> str:
        """Kembalikan informasi buku dalam satu baris."""
        return f"{self.judul:<28}{self.penulis:<18}{self.tahun}"


def cari_buku_penulis(daftar: list[Buku], penulis: str) -> list[Buku]:
    """Kembalikan buku yang nama penulisnya memuat kata kunci."""
    kunci = penulis.strip().lower()
    if not kunci:
        return []
    return [b for b in daftar if kunci in b.penulis.lower()]


def tampilkan(daftar: list[Buku]) -> None:
    """Tampilkan daftar buku dalam bentuk tabel."""
    print(f"{'No':<4}{'Judul':<28}{'Penulis':<18}Tahun")
    print("-" * 56)
    for nomor, buku in enumerate(daftar, start=1):
        print(f"{nomor:<4}{buku.info()}")


if __name__ == "__main__":
    print("=" * 60)
    print("LATIHAN 1 - LIST OF OBJECTS BUKU".center(60))
    print("=" * 60)

    daftar_buku = [
        Buku("Python Dasar", "Andi Wijaya", 2021),
        Buku("Struktur Data", "Rina Sari", 2020),
        Buku("OOP dengan Python", "Andi Wijaya", 2023),
        Buku("Basis Data", "Budi Hartono", 2019),
        Buku("Algoritma Pemrograman", "Rina Sari", 2022),
    ]

    print("[ 1. Daftar 5 buku ]")
    tampilkan(daftar_buku)

    for kata_kunci in ("Andi Wijaya", "rina", "Tere Liye"):
        print(f"\n[ Cari penulis: '{kata_kunci}' ]")
        hasil = cari_buku_penulis(daftar_buku, kata_kunci)
        if hasil:
            print(f"Ditemukan {len(hasil)} buku:")
            tampilkan(hasil)
        else:
            print("Tidak ada buku dari penulis tersebut.")
    print("=" * 60)
