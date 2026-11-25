"""Latihan 1 - Encapsulation pada class Student dan method classify()."""


class Student:
    """Mahasiswa dengan atribut public, protected, dan private."""

    def __init__(self, sid: str, name: str, gpa: float = 0.0) -> None:
        """Inisialisasi data mahasiswa."""
        self.sid = sid              # public
        self.name = name            # public
        self._credits = 0           # protected
        self.__gpa = gpa            # private

    def get_gpa(self) -> float:
        """Getter: kembalikan nilai GPA (atribut private)."""
        return self.__gpa

    def set_gpa(self, value: float) -> None:
        """Setter: ubah GPA setelah divalidasi (0.0 - 4.0)."""
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    def add_credits(self, n: int) -> None:
        """Tambah jumlah SKS; nilai negatif ditolak."""
        if n < 0:
            raise ValueError("credits tidak boleh negatif")
        self._credits += n

    def classify(self) -> str:
        """Klasifikasi mahasiswa berdasarkan GPA."""
        if self.__gpa >= 3.5:
            return "Cum Laude"
        if self.__gpa >= 2.5:
            return "Good"
        return "Remedial"


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 1 - ENCAPSULATION".center(50))
    print("=" * 50)

    print("[ 1. Contoh kode dari modul ]")
    s = Student("S100", "Ana", 3.1)
    print(s.name)
    print(s.get_gpa())
    s.set_gpa(3.75)
    print(s.get_gpa())
    s.add_credits(3)
    print(s._credits)

    print("\n[ 2. Method classify() ]")
    s2 = Student("S101", "Budi", 2.8)
    s3 = Student("S102", "Citra", 2.1)
    for mhs in (s, s2, s3):
        print(f"{mhs.sid}  {mhs.name:<6} GPA {mhs.get_gpa():.2f} -> "
              f"{mhs.classify()}")

    print("\n[ 3. Validasi lewat setter ]")
    try:
        s.set_gpa(4.5)
    except ValueError as error:
        print(f"set_gpa(4.5) ditolak   : {error}")
    try:
        s.add_credits(-2)
    except ValueError as error:
        print(f"add_credits(-2) ditolak: {error}")
    print(f"GPA {s.name} tetap      : {s.get_gpa()}")
    print("=" * 50)
