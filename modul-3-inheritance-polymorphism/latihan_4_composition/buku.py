"""Latihan 4 - Composition: class Buku memiliki objek Penulis."""


class Penulis:
    """Penulis buku."""

    def __init__(self, nama: str) -> None:
        """Inisialisasi nama penulis."""
        if not nama.strip():
            raise ValueError("Nama penulis tidak boleh kosong.")
        self.nama = nama

    def sapa(self) -> str:
        """Kembalikan kalimat perkenalan penulis."""
        return f"Saya {self.nama}, penulis buku ini."


class Buku:
    """Buku yang memiliki objek Penulis sebagai atribut (has-a)."""

    def __init__(self, judul: str, tahun: int, penulis: Penulis) -> None:
        """Inisialisasi judul, tahun, dan objek penulis."""
        if not isinstance(penulis, Penulis):
            raise TypeError("penulis harus berupa objek Penulis.")
        self.judul = judul
        self.tahun = tahun
        self.penulis = penulis  # Composition

    def info(self) -> str:
        """Kembalikan informasi buku beserta nama penulisnya."""
        return f"'{self.judul}' ({self.tahun}) oleh {self.penulis.nama}"


if __name__ == "__main__":
    print("=" * 55)
    print("LATIHAN 4 - COMPOSITION BUKU DAN PENULIS".center(55))
    print("=" * 55)

    andi = Penulis("Andi Wijaya")
    buku1 = Buku("Python Dasar", 2023, andi)
    buku2 = Buku("OOP dengan Python", 2024, andi)

    print("[ 1. Informasi buku ]")
    print(buku1.info())
    print(buku2.info())

    print("\n[ 2. Akses data penulis dari objek buku ]")
    print(f"buku1.penulis.nama   : {buku1.penulis.nama}")
    print(f"buku1.penulis.sapa() : {buku1.penulis.sapa()}")

    print("\n[ 3. Perubahan data penulis terlihat di semua buku ]")
    andi.nama = "Andi Wijaya, M.Kom."
    print(buku1.info())
    print(buku2.info())

    print("\n[ 4. Validasi ]")
    try:
        Buku("Tanpa Penulis", 2024, "Andi")  # type: ignore[arg-type]
    except TypeError as error:
        print(f"Penulis berupa teks ditolak: {error}")
    print("=" * 55)
