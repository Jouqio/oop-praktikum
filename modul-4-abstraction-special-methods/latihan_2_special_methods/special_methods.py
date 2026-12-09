"""Latihan 2 - Special methods (dunder) pada class Mahasiswa."""


class Mahasiswa:
    """Mahasiswa yang mendukung operator dan fungsi bawaan Python."""

    def __init__(self, nama: str, nilai: float) -> None:
        """Inisialisasi nama dan nilai mahasiswa."""
        self.nama = nama
        self.nilai = nilai

    def __str__(self) -> str:
        """Representasi string saat objek dicetak dengan print()."""
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other: "Mahasiswa") -> bool:
        """Operator >: bandingkan nilai dua mahasiswa."""
        return self.nilai > other.nilai

    def __add__(self, other: "Mahasiswa") -> float:
        """Operator +: jumlahkan nilai dua mahasiswa."""
        return self.nilai + other.nilai

    def __mul__(self, faktor: float) -> float:
        """Operator *: kalikan nilai dengan sebuah faktor."""
        return self.nilai * faktor

    def __len__(self) -> int:
        """Fungsi len(): kembalikan panjang nama mahasiswa."""
        return len(self.nama)

    def __eq__(self, other: object) -> bool:
        """Operator ==: dua mahasiswa sama jika nilainya sama."""
        if not isinstance(other, Mahasiswa):
            return NotImplemented
        return self.nilai == other.nilai


if __name__ == "__main__":
    print("=" * 55)
    print("LATIHAN 2 - SPECIAL METHODS".center(55))
    print("=" * 55)

    print("[ 1. Contoh kode dari modul ]")
    a = Mahasiswa("Pouster", 80)
    b = Mahasiswa("Ahmad", 90)
    print(a)
    print(b)
    if b > a:
        print(f"{b.nama} memiliki nilai lebih tinggi")
    print("Total nilai:", a + b)
    print("Nilai Ahmad x 2 =", b * 2)

    m1 = Mahasiswa("Syauqi Nuzul Abdi", 85)
    m2 = Mahasiswa("Dewi Lestari", 85)
    m3 = Mahasiswa("Rizky Ramadhan", 78)

    print("\n[ 2. Representasi string - print(obj) ]")
    for m in (m1, m2, m3):
        print(m)

    print("\n[ 3. __len__ - panjang nama ]")
    for m in (m1, m2, m3):
        print(f"len({m.nama!r}) = {len(m)}")

    print("\n[ 4. __eq__ - kesetaraan nilai ]")
    print(f"m1 == m2 -> {m1 == m2}  (85 dan 85)")
    print(f"m1 == m3 -> {m1 == m3}  (85 dan 78)")

    print("\n[ 5. Operasi matematika ]")
    print(f"m1 + m2 = {m1 + m2}  (85 + 85)")
    print(f"m1 + m3 = {m1 + m3}  (85 + 78)")
    print(f"m1 * 2  = {m1 * 2}  (85 x 2)")

    print("\n[ 6. Urutkan dengan sorted() berdasarkan nilai ]")
    daftar = [m1, a, m3, b]
    for m in sorted(daftar, key=lambda x: x.nilai):
        print(m)
    print("=" * 55)
