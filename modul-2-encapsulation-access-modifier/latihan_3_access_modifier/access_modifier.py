"""Latihan 3 - Contoh modul: access modifier pada class ProgramStudi."""


class ProgramStudi:
    """Program studi dengan atribut public, protected, dan private."""

    def __init__(self, kode: str, ketua: str) -> None:
        """Inisialisasi kode, ketua, dan anggaran program studi."""
        self.kode = kode                    # public
        self._ketua = ketua                 # protected
        self.__anggaran = 500000000         # private

    # Getter protected
    def get_ketua(self) -> str:
        """Kembalikan nama ketua program studi."""
        return self._ketua

    # Setter protected
    def set_ketua(self, nama_baru: str) -> None:
        """Ganti ketua program studi; nama kosong ditolak."""
        if not nama_baru:
            raise ValueError("Nama ketua tidak boleh kosong.")
        self._ketua = nama_baru

    # Getter private (wajib karena __anggaran private)
    def get_anggaran(self) -> int:
        """Kembalikan anggaran program studi."""
        return self.__anggaran

    # Setter private
    def set_anggaran(self, nilai: int) -> None:
        """Ubah anggaran; nilai negatif ditolak."""
        if nilai < 0:
            raise ValueError("Anggaran tidak boleh negatif.")
        self.__anggaran = nilai

    def kurangi_anggaran(self, jumlah: int) -> int:
        """Kurangi anggaran dan kembalikan sisanya."""
        if jumlah < 0:
            raise ValueError("Jumlah harus positif.")
        if jumlah > self.__anggaran:
            raise ValueError("Anggaran tidak mencukupi.")
        self.__anggaran -= jumlah
        return self.__anggaran


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 3 - CONTOH ACCESS MODIFIER".center(50))
    print("=" * 50)

    ps = ProgramStudi("TI", "Pak Wayan")

    print("Kode:", ps.kode)
    print("Ketua Prodi:", ps.get_ketua())
    print("Anggaran:", ps.get_anggaran())

    ps.set_ketua("Bu Diah")
    print("Ketua Prodi (baru):", ps.get_ketua())
    ps.kurangi_anggaran(100000000)
    print("Anggaran Tersisa:", ps.get_anggaran())
    print("=" * 50)
