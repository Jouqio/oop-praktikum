"""Latihan 1 - Class Person dan Mahasiswa dengan super()."""


class Person:
    """Class induk: data umum seseorang."""

    def __init__(self, nama: str, umur: int) -> None:
        """Inisialisasi nama dan umur dengan validasi."""
        if not nama.strip():
            raise ValueError("Nama tidak boleh kosong.")
        if umur <= 0:
            raise ValueError("Umur harus lebih dari 0.")
        self.nama = nama
        self.umur = umur

    def info(self) -> str:
        """Kembalikan informasi dasar seseorang."""
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"


class Mahasiswa(Person):
    """Class turunan Person dengan atribut tambahan nim."""

    def __init__(self, nama: str, umur: int, nim: str) -> None:
        """Inisialisasi atribut induk lewat super(), lalu nim."""
        super().__init__(nama, umur)
        if not nim.isdigit():
            raise ValueError("NIM harus berupa angka.")
        self.nim = nim

    def info(self) -> str:
        """Override info(): pakai hasil info() induk lalu tambah NIM."""
        return f"{super().info()}, NIM: {self.nim}"


if __name__ == "__main__":
    print("=" * 70)
    print("LATIHAN 1 - CLASS PERSON DAN MAHASISWA".center(70))
    print("=" * 70)

    orang = Person("Budi Santoso", 45)
    mhs = Mahasiswa("Rizky Ramadhan", 20, "202512031")

    print("[ 1. Method info() ]")
    print(f"Person    -> {orang.info()}")
    print(f"Mahasiswa -> {mhs.info()}")

    print("\n[ 2. Atribut yang diwarisi ]")
    print(f"mhs.nama  : {mhs.nama}  (dari Person)")
    print(f"mhs.umur  : {mhs.umur}  (dari Person)")
    print(f"mhs.nim   : {mhs.nim}  (milik Mahasiswa)")

    print("\n[ 3. Bukti pewarisan ]")
    print(f"issubclass(Mahasiswa, Person) : "
          f"{issubclass(Mahasiswa, Person)}")
    print(f"isinstance(mhs, Person)       : {isinstance(mhs, Person)}")
    print(f"isinstance(orang, Mahasiswa)  : "
          f"{isinstance(orang, Mahasiswa)}")

    print("\n[ 4. Validasi ]")
    try:
        Mahasiswa("Ani", 0, "202512050")
    except ValueError as error:
        print(f"Umur 0 ditolak oleh Person    : {error}")
    try:
        Mahasiswa("Ani", 19, "TI-50")
    except ValueError as error:
        print(f"NIM 'TI-50' ditolak Mahasiswa : {error}")
    print("=" * 70)
