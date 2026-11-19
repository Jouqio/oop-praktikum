"""Latihan 2 - Class Dosen dengan method ajar_mata_kuliah()."""


class Dosen:
    """Dosen pengajar di kampus."""

    def __init__(self, nama: str, nidn: str) -> None:
        """Inisialisasi nama dan NIDN dosen."""
        if not nama.strip():
            raise ValueError("Nama dosen tidak boleh kosong.")
        if not nidn.isdigit():
            raise ValueError("NIDN harus berupa angka.")
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah: str) -> str:
        """Kembalikan keterangan mata kuliah yang diajar dosen."""
        if not mata_kuliah.strip():
            return "Nama mata kuliah tidak boleh kosong."
        return f"{self.nama} mengajar {mata_kuliah}"


if __name__ == "__main__":
    print("=" * 55)
    print("LATIHAN 2 - CLASS DOSEN".center(55))
    print("=" * 55)

    dosen1 = Dosen("Andi Pratama, M.Kom.", "1122334455")
    dosen2 = Dosen("Rina Kartika, M.T.", "5544332211")

    print("[ Data Object Dosen ]")
    print(f"dosen1 -> nama: {dosen1.nama:<22} nidn: {dosen1.nidn}")
    print(f"dosen2 -> nama: {dosen2.nama:<22} nidn: {dosen2.nidn}")

    print("\n[ Method ajar_mata_kuliah() ]")
    print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))
    print(dosen2.ajar_mata_kuliah("Sistem Basis Data"))

    print("\n[ Validasi Input ]")
    print(dosen2.ajar_mata_kuliah(""))
    try:
        Dosen("Budi", "12AB")
    except ValueError as error:
        print(f"Gagal membuat dosen: {error}")
    print("=" * 55)
