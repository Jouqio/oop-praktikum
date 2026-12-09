"""Latihan 1 - Contoh modul: list of objects Mahasiswa."""


class Mahasiswa:
    """Mahasiswa dengan nama, NIM, dan IPK."""

    def __init__(self, nama: str, nim: str, ipk: float) -> None:
        """Inisialisasi data mahasiswa."""
        self.nama = nama
        self.nim = nim
        self.ipk = ipk

    def info(self) -> str:
        """Kembalikan informasi mahasiswa."""
        return f"{self.nama} (NIM: {self.nim}) - IPK: {self.ipk}"


if __name__ == "__main__":
    # Membuat list of objects
    daftar_mahasiswa = [
        Mahasiswa("Ahmad", "IT001", 3.5),
        Mahasiswa("Budi", "IT002", 3.2),
        Mahasiswa("Citra", "IT003", 3.8),
    ]

    # Mengakses list of objects
    print("=== Daftar Mahasiswa ===")
    for mhs in daftar_mahasiswa:
        print(mhs.info())

    # Filter berdasarkan IPK
    print("\n=== Mahasiswa dengan IPK > 3.5 ===")
    for mhs in daftar_mahasiswa:
        if mhs.ipk > 3.5:
            print(mhs.info())
