"""Tugas Praktikum Modul 1 - Class Mahasiswa."""


class Mahasiswa:
    """Data mahasiswa beserta IPK dan predikat kelulusannya."""

    # Class attribute
    universitas = "STITEK Bontang"

    def __init__(
        self, nama: str, nim: str, jurusan: str, ipk: float = 0.0
    ) -> None:
        """Constructor: inisialisasi nama, nim, jurusan, dan ipk."""
        if not 0.0 <= ipk <= 4.0:
            raise ValueError("IPK harus di antara 0.00 dan 4.00.")
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    def perkenalan_diri(self) -> str:
        """Kembalikan kalimat perkenalan mahasiswa."""
        return (f"Saya {self.nama} ({self.nim}), {self.jurusan}, "
                f"{Mahasiswa.universitas}")

    def update_ipk(self, ipk_baru: float) -> str:
        """Perbarui IPK jika nilainya valid (0.00 - 4.00)."""
        if not 0.0 <= ipk_baru <= 4.0:
            return (f"Gagal update IPK {self.nama}: "
                    f"{ipk_baru:.2f} di luar 0.00 - 4.00")
        ipk_lama = self.ipk
        self.ipk = ipk_baru
        return f"IPK {self.nama} diperbarui: {ipk_lama:.2f} -> {self.ipk:.2f}"

    def predikat_kelulusan(self) -> str:
        """Tentukan predikat kelulusan berdasarkan IPK."""
        if self.ipk >= 3.5:
            return "Cum Laude"
        if self.ipk >= 3.0:
            return "Sangat Memuaskan"
        if self.ipk >= 2.5:
            return "Memuaskan"
        if self.ipk >= 2.0:
            return "Lulus"
        return "Belum Lulus"


def tampilkan_tabel(daftar_mahasiswa: list[Mahasiswa]) -> None:
    """Tampilkan nama, IPK, dan predikat seluruh mahasiswa."""
    print(f"{'Nama':<20}{'NIM':<12}{'IPK':>5}   {'Predikat'}")
    print("-" * 70)
    for mhs in daftar_mahasiswa:
        print(f"{mhs.nama:<20}{mhs.nim:<12}{mhs.ipk:>5.2f}   "
              f"{mhs.predikat_kelulusan()}")


if __name__ == "__main__":
    print("=" * 70)
    print("TUGAS PRAKTIKUM MODUL 1 - CLASS MAHASISWA".center(70))
    print("=" * 70)

    # Instansiasi 3 object (mhs3 memakai nilai default ipk=0.0)
    mhs1 = Mahasiswa(
        "Syauqi Nuzul Abdi", "202512042", "Teknik Informatika", 3.75
    )
    mhs2 = Mahasiswa("Dewi Lestari", "202512015", "Sistem Informasi", 3.20)
    mhs3 = Mahasiswa("Rizky Ramadhan", "202512031", "Teknik Informatika")
    daftar = [mhs1, mhs2, mhs3]

    print("[ 1. Class attribute ]")
    print(f"Mahasiswa.universitas = {Mahasiswa.universitas}")

    print("\n[ 2. perkenalan_diri() ]")
    for mhs in daftar:
        print(mhs.perkenalan_diri())

    print("\n[ 3. predikat_kelulusan() - data awal ]")
    tampilkan_tabel(daftar)

    print("\n[ 4. update_ipk() ]")
    print(mhs3.update_ipk(2.75))
    print(mhs2.update_ipk(2.10))
    print(mhs1.update_ipk(4.50))

    print("\n[ 5. predikat_kelulusan() - setelah update ]")
    tampilkan_tabel(daftar)
    print("=" * 70)
