"""Tugas Praktikum Modul 2 - Program OOP Perpustakaan sederhana."""


class Buku:
    """Buku: judul, penulis, kode_buku public; _stok protected;
    __lokasi_rak private."""

    def __init__(self, judul: str, penulis: str, kode_buku: str,
                 stok: int, lokasi_rak: str) -> None:
        """Inisialisasi data buku."""
        if stok < 0:
            raise ValueError("Stok awal tidak boleh negatif.")
        self.judul = judul                  # public
        self.penulis = penulis              # public
        self.kode_buku = kode_buku          # public
        self._stok = stok                   # protected
        self.__lokasi_rak = lokasi_rak      # private

    def get_lokasi_rak(self) -> str:
        """Getter lokasi rak (atribut private)."""
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi_baru: str) -> None:
        """Setter lokasi rak; lokasi kosong ditolak."""
        if not lokasi_baru.strip():
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = lokasi_baru

    def get_stok(self) -> int:
        """Getter stok (atribut protected)."""
        return self._stok

    def tambah_stok(self, jumlah: int = 1) -> None:
        """Tambah stok buku; jumlah harus positif."""
        if jumlah <= 0:
            raise ValueError("Jumlah tambah stok harus positif.")
        self._stok += jumlah

    def kurangi_stok(self, jumlah: int = 1) -> None:
        """Kurangi stok buku; stok tidak boleh kurang dari 0."""
        if jumlah <= 0:
            raise ValueError("Jumlah kurangi stok harus positif.")
        if jumlah > self._stok:
            raise ValueError(f"Stok buku '{self.judul}' habis.")
        self._stok -= jumlah

    def info(self) -> str:
        """Kembalikan informasi buku dalam satu baris."""
        return (f"{self.kode_buku:<7}{self.judul:<24}{self.penulis:<16}"
                f"{self._stok:>4}  {self.__lokasi_rak}")


class Peminjaman:
    """Data peminjaman; berelasi association dengan Buku."""

    def __init__(self, buku: Buku, tanggal_pinjam: str) -> None:
        """Inisialisasi peminjaman untuk satu buku."""
        self.buku = buku                    # association ke Buku
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = "-"
        self.status = "Dipinjam"

    def info_peminjaman(self) -> str:
        """Kembalikan informasi peminjaman dalam satu baris."""
        return (f"{self.kode_buku:<7}{self.buku.judul:<24}"
                f"{self.tanggal_pinjam:<12}{self.tanggal_kembali:<12}"
                f"{self.status}")


class Anggota:
    """Anggota: id_anggota, nama public; _maks_pinjam protected;
    __status_aktif private; daftar_peminjaman (aggregation)."""

    def __init__(self, id_anggota: str, nama: str,
                 maks_pinjam: int = 3) -> None:
        """Inisialisasi data anggota dengan status aktif."""
        self.id_anggota = id_anggota        # public
        self.nama = nama                    # public
        self._maks_pinjam = maks_pinjam     # protected
        self.__status_aktif = True          # private
        self.daftar_peminjaman: list[Peminjaman] = []  # aggregation

    def get_status(self) -> bool:
        """Getter status keanggotaan (atribut private)."""
        return self.__status_aktif

    def set_status(self, aktif: bool) -> None:
        """Setter status keanggotaan; nilai harus True atau False."""
        if not isinstance(aktif, bool):
            raise ValueError("Status harus bernilai True atau False.")
        self.__status_aktif = aktif

    def jumlah_dipinjam(self) -> int:
        """Hitung buku yang masih dipinjam."""
        return sum(1 for p in self.daftar_peminjaman
                   if p.status == "Dipinjam")

    def pinjam_buku(self, peminjaman: Peminjaman) -> str:
        """Tambahkan peminjaman jika anggota aktif dan stok tersedia."""
        if not self.__status_aktif:
            raise ValueError(f"Anggota {self.nama} tidak aktif.")
        if self.jumlah_dipinjam() >= self._maks_pinjam:
            raise ValueError(f"{self.nama} sudah mencapai batas "
                             f"{self._maks_pinjam} buku.")
        peminjaman.buku.kurangi_stok()
        self.daftar_peminjaman.append(peminjaman)
        return f"{self.nama} meminjam '{peminjaman.buku.judul}'"

    def kembalikan_buku(self, kode_buku: str, tanggal_kembali: str) -> str:
        """Kembalikan buku yang sedang dipinjam dan tambah stoknya."""
        for p in self.daftar_peminjaman:
            if p.kode_buku == kode_buku and p.status == "Dipinjam":
                p.tanggal_kembali = tanggal_kembali
                p.status = "Dikembalikan"
                p.buku.tambah_stok()
                return f"{self.nama} mengembalikan '{p.buku.judul}'"
        raise ValueError(f"{self.nama} tidak meminjam {kode_buku}.")

    def info(self) -> str:
        """Kembalikan informasi anggota dalam satu baris."""
        status = "Aktif" if self.__status_aktif else "Nonaktif"
        return (f"{self.id_anggota:<7}{self.nama:<20}{status:<10}"
                f"{self.jumlah_dipinjam()}/{self._maks_pinjam}")


class Perpustakaan:
    """Perpustakaan yang membuat dan memiliki objek Buku (composition)."""

    def __init__(self, nama: str) -> None:
        """Inisialisasi nama perpustakaan dan koleksi buku kosong."""
        self.nama = nama
        self.koleksi: list[Buku] = []

    def tambah_buku(self, judul: str, penulis: str, kode_buku: str,
                    stok: int, lokasi_rak: str) -> Buku:
        """Buat objek Buku baru di dalam perpustakaan."""
        buku = Buku(judul, penulis, kode_buku, stok, lokasi_rak)
        self.koleksi.append(buku)
        return buku

    def tampilkan_buku(self) -> None:
        """Tampilkan seluruh koleksi buku beserta stoknya."""
        print(f"{'Kode':<7}{'Judul':<24}{'Penulis':<16}{'Stok':>4}  Rak")
        print("-" * 60)
        for buku in self.koleksi:
            print(buku.info())


def tampilkan_anggota(daftar: list[Anggota]) -> None:
    """Tampilkan informasi seluruh anggota."""
    print(f"{'ID':<7}{'Nama':<20}{'Status':<10}Pinjam/Maks")
    print("-" * 48)
    for anggota in daftar:
        print(anggota.info())


def tampilkan_peminjaman(anggota: Anggota) -> None:
    """Tampilkan daftar peminjaman seorang anggota."""
    print(f"{anggota.id_anggota} - {anggota.nama}")
    print(f"{'Kode':<7}{'Judul':<24}{'Pinjam':<12}{'Kembali':<12}Status")
    print("-" * 68)
    for p in anggota.daftar_peminjaman:
        print(p.info_peminjaman())


if __name__ == "__main__":
    print("=" * 68)
    print("TUGAS PRAKTIKUM MODUL 2 - PERPUSTAKAAN".center(68))
    print("=" * 68)

    perpus = Perpustakaan("Perpustakaan STITEK")

    # 1. Buat 3 buku (composition: dibuat oleh Perpustakaan)
    b1 = perpus.tambah_buku("Python Dasar", "Andi Wijaya", "B001", 3, "A-01")
    b2 = perpus.tambah_buku("Struktur Data", "Rina Sari", "B002", 2, "A-02")
    b3 = perpus.tambah_buku("Basis Data", "Budi Hartono", "B003", 1, "B-01")

    # 2. Buat 2 anggota
    a1 = Anggota("A01", "Syauqi Nuzul Abdi")
    a2 = Anggota("A02", "Dewi Lestari", maks_pinjam=2)

    print("[ 1. Informasi buku dan stok awal ]")
    perpus.tampilkan_buku()

    print("\n[ 2. Informasi anggota ]")
    tampilkan_anggota([a1, a2])

    print("\n[ 3. Proses peminjaman ]")
    print(a1.pinjam_buku(Peminjaman(b1, "25-11-2026")))
    print(a1.pinjam_buku(Peminjaman(b2, "25-11-2026")))
    print(a2.pinjam_buku(Peminjaman(b3, "25-11-2026")))

    print("\n[ 4. Stok buku setelah dipinjam ]")
    perpus.tampilkan_buku()

    print("\n[ 5. Pengembalian buku ]")
    print(a1.kembalikan_buku("B002", "02-12-2026"))
    b3.set_lokasi_rak("B-03")
    print(f"Lokasi rak '{b3.judul}' dipindah ke {b3.get_lokasi_rak()}")

    print("\n[ 6. Daftar peminjaman masing-masing anggota ]")
    tampilkan_peminjaman(a1)
    print()
    tampilkan_peminjaman(a2)

    print("\n[ 7. Kondisi akhir buku dan anggota ]")
    perpus.tampilkan_buku()
    print()
    a2.set_status(False)
    tampilkan_anggota([a1, a2])

    print("\n[ 8. Validasi ]")
    uji = [
        ("Pinjam buku stok habis", lambda: a1.pinjam_buku(
            Peminjaman(b3, "26-11-2026"))),
        ("Anggota nonaktif pinjam", lambda: a2.pinjam_buku(
            Peminjaman(b1, "26-11-2026"))),
        ("Kembalikan buku lain", lambda: a1.kembalikan_buku(
            "B003", "26-11-2026")),
        ("Lokasi rak kosong", lambda: b1.set_lokasi_rak("")),
    ]
    for label, aksi in uji:
        try:
            aksi()
        except ValueError as error:
            print(f"{label:<25}: {error}")
    print("=" * 68)
