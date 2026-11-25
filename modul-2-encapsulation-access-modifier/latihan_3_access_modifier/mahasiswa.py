"""Latihan 3 - Class Mahasiswa dengan atribut public, protected, private."""


class Mahasiswa:
    """Mahasiswa: nim & nama public, semester protected, IPK private."""

    def __init__(self, nim: str, nama: str, semester: int,
                 ipk: float) -> None:
        """Inisialisasi data mahasiswa melalui setter agar tervalidasi."""
        self.nim = nim              # public
        self.nama = nama            # public
        self._semester = 1          # protected
        self.__ipk = 0.0            # private
        self.set_semester(semester)
        self.set_ipk(ipk)

    def get_semester(self) -> int:
        """Getter atribut protected _semester."""
        return self._semester

    def set_semester(self, semester: int) -> None:
        """Setter _semester; harus di antara 1 dan 14."""
        if not 1 <= semester <= 14:
            raise ValueError("Semester harus di antara 1 dan 14.")
        self._semester = semester

    def get_ipk(self) -> float:
        """Getter atribut private __ipk."""
        return self.__ipk

    def set_ipk(self, ipk: float) -> None:
        """Setter __ipk; harus di antara 0.00 dan 4.00."""
        if not 0.0 <= ipk <= 4.0:
            raise ValueError("IPK harus di antara 0.00 dan 4.00.")
        self.__ipk = round(ipk, 2)

    def info(self) -> str:
        """Kembalikan data mahasiswa dalam satu baris."""
        return (f"{self.nim:<11}{self.nama:<18}{self._semester:^10}"
                f"{self.__ipk:>5.2f}")


def tampilkan(daftar: list[Mahasiswa]) -> None:
    """Tampilkan data mahasiswa dalam bentuk tabel."""
    print(f"{'NIM':<11}{'Nama':<18}{'Semester':^10}{'IPK':>5}")
    print("-" * 44)
    for mhs in daftar:
        print(mhs.info())


if __name__ == "__main__":
    print("=" * 55)
    print("LATIHAN 3 - CLASS MAHASISWA (ACCESS MODIFIER)".center(55))
    print("=" * 55)

    mhs1 = Mahasiswa("202512042", "Syauqi Nuzul Abdi", 3, 3.45)
    mhs2 = Mahasiswa("202512015", "Dewi Lestari", 3, 3.10)

    print("[ 1. Data awal ]")
    tampilkan([mhs1, mhs2])

    print("\n[ 2. Ganti semester dan IPK lewat setter ]")
    mhs1.set_semester(4)
    mhs1.set_ipk(3.62)
    mhs2.set_semester(4)
    mhs2.set_ipk(3.28)
    tampilkan([mhs1, mhs2])

    print("\n[ 3. Uji akses dari luar class ]")
    print(f"mhs1.nama (public)          : {mhs1.nama}")
    print(f"mhs1._semester (protected)  : {mhs1._semester}  (bisa, "
          "tapi tidak dianjurkan)")
    try:
        print(mhs1.__ipk)  # type: ignore[attr-defined]
    except AttributeError:
        print("mhs1.__ipk (private)        : AttributeError")
    print(f"mhs1._Mahasiswa__ipk        : "
          f"{mhs1._Mahasiswa__ipk}  (name mangling)")  # type: ignore
    print(f"mhs1.get_ipk() (getter)     : {mhs1.get_ipk()}")

    print("\n[ 4. Validasi setter ]")
    try:
        mhs2.set_ipk(4.8)
    except ValueError as error:
        print(f"set_ipk(4.8) ditolak      : {error}")
    try:
        mhs2.set_semester(0)
    except ValueError as error:
        print(f"set_semester(0) ditolak   : {error}")
    print("=" * 55)
