"""Latihan 4 - Contoh modul: class BankAccount dengan instance methods."""


class BankAccount:
    """Rekening bank sederhana."""

    def __init__(self, pemilik: str, saldo: float = 0) -> None:
        """Inisialisasi pemilik dan saldo awal."""
        self.pemilik = pemilik
        self.saldo = saldo

    def setor(self, jumlah: float) -> str:
        """Tambah saldo jika jumlah positif."""
        if jumlah > 0:
            self.saldo += jumlah
            return f"Berhasil setor {jumlah}. Saldo: {self.saldo}"
        return "Jumlah setor harus positif"

    def tarik(self, jumlah: float) -> str:
        """Kurangi saldo jika jumlah valid dan saldo cukup."""
        if 0 < jumlah <= self.saldo:
            self.saldo -= jumlah
            return f"Berhasil tarik {jumlah}. Saldo: {self.saldo}"
        return "Saldo tidak mencukupi"

    def info_saldo(self) -> str:
        """Kembalikan informasi saldo."""
        return f"Saldo {self.pemilik}: {self.saldo}"


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 4 - CONTOH INSTANCE METHODS".center(50))
    print("=" * 50)

    akun = BankAccount("Alice", 1000)
    print(akun.setor(500))
    print(akun.tarik(200))
    print(akun.info_saldo())
    print("=" * 50)
