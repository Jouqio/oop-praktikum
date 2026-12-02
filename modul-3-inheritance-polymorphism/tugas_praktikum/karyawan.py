"""Tugas Praktikum Modul 3 - Karyawan, Manager, Programmer, Departemen."""


def format_rupiah(nilai: float) -> str:
    """Ubah angka menjadi format Rupiah, misal 1500000 -> Rp1.500.000."""
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


class Karyawan:
    """Class induk karyawan."""

    jabatan = "Karyawan"

    def __init__(self, nama: str, gaji_pokok: float) -> None:
        """Inisialisasi nama dan gaji pokok."""
        if not nama.strip():
            raise ValueError("Nama karyawan tidak boleh kosong.")
        if gaji_pokok <= 0:
            raise ValueError("Gaji pokok harus lebih dari 0.")
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def gaji_total(self) -> float:
        """Gaji total karyawan biasa sama dengan gaji pokok."""
        return self.gaji_pokok

    def info_gaji(self) -> str:
        """Kembalikan informasi gaji karyawan."""
        return (f"{self.jabatan} - {self.nama}\n"
                f"  Gaji pokok : {format_rupiah(self.gaji_pokok):>14}")


class Manager(Karyawan):
    """Manager: Karyawan dengan tambahan tunjangan."""

    jabatan = "Manager"

    def __init__(self, nama: str, gaji_pokok: float,
                 tunjangan: float) -> None:
        """Inisialisasi atribut induk lewat super(), lalu tunjangan."""
        super().__init__(nama, gaji_pokok)
        if tunjangan < 0:
            raise ValueError("Tunjangan tidak boleh negatif.")
        self.tunjangan = tunjangan

    def gaji_total(self) -> float:
        """Gaji total = gaji pokok + tunjangan."""
        return super().gaji_total() + self.tunjangan

    def info_gaji(self) -> str:
        """Override: tampilkan gaji pokok, tunjangan, dan gaji total."""
        return (f"{super().info_gaji()}\n"
                f"  Tunjangan  : {format_rupiah(self.tunjangan):>14}\n"
                f"  Gaji total : {format_rupiah(self.gaji_total()):>14}")


class Programmer(Karyawan):
    """Programmer: Karyawan dengan tambahan bonus."""

    jabatan = "Programmer"

    def __init__(self, nama: str, gaji_pokok: float, bonus: float) -> None:
        """Inisialisasi atribut induk lewat super(), lalu bonus."""
        super().__init__(nama, gaji_pokok)
        if bonus < 0:
            raise ValueError("Bonus tidak boleh negatif.")
        self.bonus = bonus

    def gaji_total(self) -> float:
        """Gaji total = gaji pokok + bonus."""
        return super().gaji_total() + self.bonus

    def info_gaji(self) -> str:
        """Override: tampilkan gaji pokok, bonus, dan gaji total."""
        return (f"{super().info_gaji()}\n"
                f"  Bonus      : {format_rupiah(self.bonus):>14}\n"
                f"  Gaji total : {format_rupiah(self.gaji_total()):>14}")


class Departemen:
    """Departemen yang memiliki daftar objek Karyawan (composition)."""

    def __init__(self, nama: str) -> None:
        """Inisialisasi nama departemen dan daftar karyawan kosong."""
        self.nama = nama
        self.daftar_karyawan: list[Karyawan] = []

    def tambah_karyawan(self, karyawan: Karyawan) -> str:
        """Tambahkan karyawan; hanya objek Karyawan yang diterima."""
        if not isinstance(karyawan, Karyawan):
            raise TypeError("Yang ditambahkan harus objek Karyawan.")
        self.daftar_karyawan.append(karyawan)
        return f"{karyawan.jabatan} {karyawan.nama} masuk {self.nama}"

    def tampilkan_karyawan(self) -> None:
        """Tampilkan info gaji semua karyawan dan total pengeluaran."""
        print(f"Departemen {self.nama} "
              f"({len(self.daftar_karyawan)} karyawan)")
        print("-" * 40)
        for karyawan in self.daftar_karyawan:
            print(karyawan.info_gaji())  # polymorphism
            print("-" * 40)
        total = sum(k.gaji_total() for k in self.daftar_karyawan)
        print(f"Total gaji departemen : {format_rupiah(total)}")


class Freelancer:
    """Bukan turunan Karyawan, tetapi memiliki method info_gaji()."""

    def __init__(self, nama: str, honor: float) -> None:
        """Inisialisasi nama dan honor proyek."""
        self.nama = nama
        self.honor = honor

    def info_gaji(self) -> str:
        """Kembalikan informasi honor freelancer."""
        return (f"Freelancer - {self.nama}\n"
                f"  Honor      : {format_rupiah(self.honor):>14}")


def cetak_slip(obj) -> None:
    """Duck typing: cetak slip untuk objek apa pun yang punya info_gaji()."""
    print(obj.info_gaji())


if __name__ == "__main__":
    print("=" * 60)
    print("TUGAS PRAKTIKUM MODUL 3 - SISTEM GAJI KARYAWAN".center(60))
    print("=" * 60)

    print("[ 1. Instansiasi 2 Manager dan 2 Programmer ]")
    m1 = Manager("Andi Pratama", 12000000, 4000000)
    m2 = Manager("Rina Kartika", 11000000, 3500000)
    p1 = Programmer("Syauqi Nuzul Abdi", 8000000, 2000000)
    p2 = Programmer("Dewi Lestari", 7500000, 1500000)
    for k in (m1, m2, p1, p2):
        print(f"{type(k).__name__:<11}: {k.nama}")

    print("\n[ 2. Tambah karyawan ke departemen ]")
    dept = Departemen("Teknologi Informasi")
    for k in (m1, m2, p1, p2):
        print(dept.tambah_karyawan(k))

    print("\n[ 3. Info gaji semua karyawan ]")
    dept.tampilkan_karyawan()

    print("\n[ 4. Bukti inheritance dan super() ]")
    print(f"issubclass(Manager, Karyawan)    : "
          f"{issubclass(Manager, Karyawan)}")
    print(f"issubclass(Programmer, Karyawan) : "
          f"{issubclass(Programmer, Karyawan)}")
    print(f"p1.gaji_pokok (dari Karyawan)    : "
          f"{format_rupiah(p1.gaji_pokok)}")

    print("\n[ 5. Duck typing dengan cetak_slip() ]")
    for obj in (m1, p1, Freelancer("Budi Hartono", 5000000)):
        cetak_slip(obj)

    print("\n[ 6. Validasi ]")
    uji = [
        ("Gaji pokok 0", lambda: Programmer("Ani", 0, 500000)),
        ("Tunjangan negatif", lambda: Manager("Ani", 9000000, -1)),
        ("Tambah Freelancer", lambda: dept.tambah_karyawan(
            Freelancer("Budi", 1)))  # type: ignore[arg-type]
    ]
    for label, aksi in uji:
        try:
            aksi()
        except (ValueError, TypeError) as error:
            print(f"{label:<18}: {error}")
    print("=" * 60)
