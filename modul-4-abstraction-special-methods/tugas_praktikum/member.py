"""Tugas Praktikum Modul 4 - Pengguna, Member, dan exception poin."""

from abc import ABC, abstractmethod


class PoinTidakValidError(Exception):
    """Dilempar jika poin member bernilai negatif."""


class Pengguna(ABC):
    """Abstract class pengguna; setiap turunan wajib punya akses()."""

    def __init__(self, nama: str) -> None:
        """Inisialisasi nama pengguna."""
        self.nama = nama

    @abstractmethod
    def akses(self) -> str:
        """Kembalikan hak akses pengguna."""


class Member(Pengguna):
    """Member: turunan Pengguna dengan atribut poin."""

    def __init__(self, nama: str, poin: int) -> None:
        """Inisialisasi nama lewat super(), lalu poin yang divalidasi."""
        super().__init__(nama)
        if poin < 0:
            raise PoinTidakValidError(
                f"Poin {poin} tidak valid, tidak boleh negatif.")
        self.poin = poin

    def akses(self) -> str:
        """Hak akses member: katalog, tukar poin, dan diskon jika >= 100."""
        hak = ["lihat katalog", "tukar poin"]
        if self.poin >= 100:
            hak.append("diskon member 10%")
        return f"{self.nama} dapat: {', '.join(hak)}"

    def __str__(self) -> str:
        """Tampilan objek: Member: Nama – Poin: X."""
        return f"Member: {self.nama} – Poin: {self.poin}"

    def __add__(self, other: "Member") -> int:
        """Operator +: jumlahkan poin dua member."""
        return self.poin + other.poin

    def __len__(self) -> int:
        """Fungsi len(): kembalikan panjang nama member."""
        return len(self.nama)


def input_member(nama: str) -> Member:
    """Minta poin dari user sampai valid, lalu buat objek Member."""
    while True:
        teks = input(f"Masukkan poin untuk {nama}: ").strip()
        try:
            if teks == "":
                print("  Poin tidak boleh kosong, silakan isi angka.")
                continue
            member = Member(nama, int(teks))
        except ValueError:
            print(f"  [ValueError] '{teks}' bukan angka bulat.")
        except PoinTidakValidError as e:
            print(f"  [PoinTidakValidError] {e}")
        else:
            print(f"  Member {nama} berhasil dibuat.")
            return member


if __name__ == "__main__":
    print("=" * 60)
    print("TUGAS PRAKTIKUM MODUL 4 - MEMBER".center(60))
    print("=" * 60)

    print("[ 1. Input poin member ]")
    m1 = input_member("Syauqi Nuzul Abdi")
    m2 = input_member("Dewi Lestari")

    print("\n[ 2. Info member - print() ]")
    print(m1)
    print(m2)

    print("\n[ 3. Hak akses - akses() ]")
    print(m1.akses())
    print(m2.akses())

    print("\n[ 4. Jumlah poin - m1 + m2 ]")
    print(f"m1 + m2 = {m1 + m2}")

    print("\n[ 5. Panjang nama - len(m1) ]")
    print(f"len(m1) = {len(m1)}")

    print("\n[ 6. Abstract class Pengguna tidak bisa diinstansiasi ]")
    try:
        Pengguna("Tamu")  # type: ignore[abstract]
    except TypeError:
        print("Pengguna('Tamu') ditolak: akses() belum diimplementasikan.")
    print("=" * 60)
