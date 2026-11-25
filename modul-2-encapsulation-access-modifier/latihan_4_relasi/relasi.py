"""Latihan 4 - Relasi antar class: association, aggregation, composition."""


class Nilai:
    """Nilai mata kuliah milik seorang mahasiswa."""

    def __init__(self, kode_mk: str, skor: float) -> None:
        """Inisialisasi kode mata kuliah dan skor."""
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    """Mahasiswa yang menyimpan daftar Nilai (aggregation)."""

    def __init__(self, nim: str, nama: str) -> None:
        """Inisialisasi NIM, nama, dan daftar nilai kosong."""
        self.nim = nim
        self.nama = nama
        self.daftar_nilai: list[Nilai] = []  # agregasi

    def tambah_nilai(self, nilai: Nilai) -> None:
        """Tambahkan objek Nilai ke mahasiswa."""
        self.daftar_nilai.append(nilai)

    def rata_rata(self) -> float:
        """Kembalikan rata-rata skor seluruh nilai mahasiswa."""
        if not self.daftar_nilai:
            return 0.0
        total = sum(n.skor for n in self.daftar_nilai)
        return round(total / len(self.daftar_nilai), 2)


class MataKuliah:
    """Mata kuliah dengan kode dan nama."""

    def __init__(self, kode: str, nama: str) -> None:
        """Inisialisasi kode dan nama mata kuliah."""
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    """Program studi yang menyimpan daftar MataKuliah (aggregation)."""

    def __init__(self, nama: str) -> None:
        """Inisialisasi nama dan daftar mata kuliah kosong."""
        self.nama = nama
        self.daftar_matakuliah: list[MataKuliah] = []  # agregasi

    def tambah_matakuliah(self, mk: MataKuliah) -> None:
        """Tambahkan mata kuliah ke program studi."""
        self.daftar_matakuliah.append(mk)


class Universitas:
    """Universitas yang membuat ProgramStudi di dalamnya (composition)."""

    def __init__(self, nama: str) -> None:
        """Inisialisasi nama dan daftar program studi kosong."""
        self.nama = nama
        self.programs: list[ProgramStudi] = []

    def buat_program(self, nama_prodi: str) -> ProgramStudi:
        """Buat objek ProgramStudi baru milik universitas ini."""
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


def report_program(prodi: ProgramStudi,
                   semua_mahasiswa: list[Mahasiswa]) -> None:
    """Tampilkan rata-rata nilai mahasiswa pada mata kuliah prodi."""
    print(f"Program Studi: {prodi.nama}")
    print("Matakuliah:",
          ", ".join([mk.kode for mk in prodi.daftar_matakuliah]) or "-")
    print("Mahasiswa dan rata-rata nilai:")
    for m in semua_mahasiswa:
        relevan = [n for n in m.daftar_nilai
                   if any(n.kode_mk == mk.kode
                          for mk in prodi.daftar_matakuliah)]
        if relevan:
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"       {m.nim} - {m.nama}: {round(avg, 2)}")
    print("-" * 40)


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 4 - RELASI ANTAR CLASS".center(50))
    print("=" * 50)

    # Composition: ProgramStudi dibuat oleh Universitas
    uni = Universitas("Universitas A")
    prodi_ti = uni.buat_program("Teknik Informatika")
    prodi_si = uni.buat_program("Sistem Informasi")      # prodi baru 1
    prodi_te = uni.buat_program("Teknik Elektro")        # prodi baru 2

    # Aggregation: MataKuliah dibuat di luar lalu ditambahkan ke prodi
    prodi_ti.tambah_matakuliah(MataKuliah("TI101", "Pemrograman Dasar"))
    prodi_ti.tambah_matakuliah(MataKuliah("TI102", "Struktur Data"))
    prodi_si.tambah_matakuliah(MataKuliah("SI101", "Sistem Basis Data"))
    prodi_si.tambah_matakuliah(MataKuliah("SI102", "Analisis Sistem"))
    prodi_te.tambah_matakuliah(MataKuliah("TE101", "Rangkaian Listrik"))
    prodi_te.tambah_matakuliah(MataKuliah("TE102", "Elektronika Dasar"))

    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Rizky")

    # Association: objek Nilai dikenalkan ke mahasiswa
    m1.tambah_nilai(Nilai("TI101", 85))
    m1.tambah_nilai(Nilai("TI102", 78))
    m1.tambah_nilai(Nilai("SI101", 88))
    m2.tambah_nilai(Nilai("TI101", 90))
    m2.tambah_nilai(Nilai("SI102", 82))
    m3.tambah_nilai(Nilai("TE101", 75))
    m3.tambah_nilai(Nilai("TE102", 80))
    m3.tambah_nilai(Nilai("TI102", 70))
    semua = [m1, m2, m3]

    print(f"[ Daftar mata kuliah - {uni.nama} ]")
    for prodi in uni.programs:
        print(f"{prodi.nama}:")
        for mk in prodi.daftar_matakuliah:
            print(f"   {mk.kode} - {mk.nama}")

    print("\n[ Daftar nilai dan rata-rata mahasiswa ]")
    for m in semua:
        nilai = ", ".join(f"{n.kode_mk}={n.skor}" for n in m.daftar_nilai)
        print(f"{m.nim} - {m.nama:<6}: {nilai}")
        print(f"{'':<16}rata-rata = {m.rata_rata()}")

    print("\n[ report_program() untuk setiap Program Studi ]")
    for prodi in uni.programs:
        report_program(prodi, semua)
    print("=" * 50)
