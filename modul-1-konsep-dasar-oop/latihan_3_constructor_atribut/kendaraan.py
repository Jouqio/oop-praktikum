"""Latihan 3 - Class Kendaraan: class attribute vs instance attribute."""


class Kendaraan:
    """Kendaraan bermotor."""

    # Class attribute: dimiliki class, dipakai bersama semua object
    bahan_bakar = "Bensin"

    def __init__(self, merk: str, warna: str, tahun: int) -> None:
        """Constructor: inisialisasi instance attribute merk, warna, tahun."""
        if not merk.strip() or not warna.strip():
            raise ValueError("Merk dan warna tidak boleh kosong.")
        if tahun < 1900:
            raise ValueError("Tahun kendaraan tidak valid.")
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info(self) -> str:
        """Kembalikan data kendaraan dalam satu baris."""
        return (f"{self.merk:<14} {self.warna:<7} {self.tahun}  "
                f"BBM: {self.bahan_bakar}")


if __name__ == "__main__":
    print("=" * 55)
    print("LATIHAN 3 - CLASS KENDARAAN".center(55))
    print("=" * 55)

    mobil = Kendaraan("Toyota Avanza", "Hitam", 2020)
    motor = Kendaraan("Honda Beat", "Merah", 2022)

    print("[ 1. Data awal ]")
    print(mobil.info())
    print(motor.info())

    print("\n[ 2. Akses instance attribute vs class attribute ]")
    print(f"mobil.merk            : {mobil.merk}  (instance)")
    print(f"motor.merk            : {motor.merk}  (instance)")
    print(f"Kendaraan.bahan_bakar : {Kendaraan.bahan_bakar}  (class)")
    print(f"mobil.bahan_bakar     : {mobil.bahan_bakar}  (dibaca dari class)")

    print("\n[ 3. Ubah class attribute -> semua object berubah ]")
    Kendaraan.bahan_bakar = "Pertamax"
    print(mobil.info())
    print(motor.info())

    print("\n[ 4. Ubah lewat object -> hanya object itu berubah ]")
    motor.bahan_bakar = "Listrik"
    print(mobil.info())
    print(motor.info())
    print(f"Kendaraan.bahan_bakar tetap: {Kendaraan.bahan_bakar}")

    print("\n[ 5. Validasi input ]")
    try:
        Kendaraan("Suzuki Ertiga", "Putih", 1800)
    except ValueError as error:
        print(f"Gagal membuat kendaraan: {error}")
    print("=" * 55)
