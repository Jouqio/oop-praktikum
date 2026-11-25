"""Latihan 2 - Konsep parameter self pada class MataKuliah dan Mahasiswa."""


class MataKuliah:
    """Mata kuliah yang menyimpan daftar mahasiswa peserta."""

    def __init__(self, kode: str, nama: str) -> None:
        """Inisialisasi kode, nama, dan daftar mahasiswa kosong."""
        self.kode = kode
        self.nama = nama
        self.mahasiswa: list[Mahasiswa] = []

    def tambah_mahasiswa(self, mhs: "Mahasiswa") -> None:
        """Daftarkan mahasiswa ke mata kuliah ini."""
        self.mahasiswa.append(mhs)

    def daftar_mahasiswa(self) -> list[str]:
        """Kembalikan nama seluruh mahasiswa peserta."""
        return [m.nama for m in self.mahasiswa]

    def jumlah_mahasiswa(self) -> int:
        """Kembalikan jumlah mahasiswa peserta."""
        return len(self.mahasiswa)


class Mahasiswa:
    """Mahasiswa dengan NIM dan nama."""

    def __init__(self, nim: str, nama: str) -> None:
        """Inisialisasi NIM dan nama mahasiswa."""
        self.nim = nim
        self.nama = nama


if __name__ == "__main__":
    print("=" * 55)
    print("LATIHAN 2 - KONSEP PARAMETER SELF".center(55))
    print("=" * 55)

    mk1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk2 = MataKuliah("TI102", "Struktur Data")

    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Rizky")

    mk1.tambah_mahasiswa(m1)
    mk1.tambah_mahasiswa(m2)
    mk1.tambah_mahasiswa(m3)
    mk2.tambah_mahasiswa(m2)
    mk2.tambah_mahasiswa(m3)

    for mk in (mk1, mk2):
        print(f"\n[ {mk.kode} - {mk.nama} ]")
        print(f"Daftar mahasiswa : {', '.join(mk.daftar_mahasiswa())}")
        print(f"Jumlah mahasiswa : {mk.jumlah_mahasiswa()}")

    print("\n[ self menunjuk ke object yang berbeda ]")
    print(f"mk1.mahasiswa is mk2.mahasiswa -> "
          f"{mk1.mahasiswa is mk2.mahasiswa}")
    print("=" * 55)
