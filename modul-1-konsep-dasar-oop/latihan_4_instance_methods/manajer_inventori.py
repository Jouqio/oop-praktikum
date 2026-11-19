"""Latihan 4 - Class ManajerInventori: tambah, kurangi, dan lihat stok."""


class ManajerInventori:
    """Mengelola stok barang di gudang."""

    def __init__(self, nama_gudang: str) -> None:
        """Inisialisasi gudang dengan inventori kosong."""
        self.nama_gudang = nama_gudang
        self.inventori: dict[str, int] = {}

    def tambah_barang(self, nama_barang: str, jumlah: int) -> str:
        """Tambah barang baru atau tambah stok barang yang sudah ada."""
        if not nama_barang.strip():
            return "Gagal: nama barang tidak boleh kosong."
        if jumlah <= 0:
            return "Gagal: jumlah tambah harus lebih dari 0."
        stok_lama = self.inventori.get(nama_barang, 0)
        stok_baru = stok_lama + jumlah
        self.inventori[nama_barang] = stok_baru
        return (f"Tambah {nama_barang} +{jumlah} "
                f"(stok {stok_lama} -> {stok_baru})")

    def hapus_barang(self, nama_barang: str, jumlah: int) -> str:
        """Kurangi stok barang; barang dihapus jika stok menjadi 0."""
        if nama_barang not in self.inventori:
            return f"Gagal: {nama_barang} tidak ada di inventori."
        if jumlah <= 0:
            return "Gagal: jumlah kurang harus lebih dari 0."
        stok_lama = self.inventori[nama_barang]
        if jumlah > stok_lama:
            return f"Gagal: stok {nama_barang} hanya {stok_lama}."
        sisa = stok_lama - jumlah
        if sisa == 0:
            del self.inventori[nama_barang]
            return (f"Kurang {nama_barang} -{jumlah} "
                    "(stok habis, barang dihapus)")
        self.inventori[nama_barang] = sisa
        return f"Kurang {nama_barang} -{jumlah} (stok {stok_lama} -> {sisa})"

    def lihat_inventori(self) -> str:
        """Kembalikan daftar inventori dalam bentuk tabel teks."""
        if not self.inventori:
            return "(Inventori kosong)"
        baris = [f"{'No':<4}{'Nama Barang':<16}{'Stok':>6}", "-" * 26]
        for nomor, (nama, stok) in enumerate(self.inventori.items(), start=1):
            baris.append(f"{nomor:<4}{nama:<16}{stok:>6}")
        return "\n".join(baris)


if __name__ == "__main__":
    print("=" * 55)
    print("LATIHAN 4 - CLASS MANAJER INVENTORI".center(55))
    print("=" * 55)

    gudang = ManajerInventori("Gudang ATK")

    print("[ 1. tambah_barang() ]")
    print(gudang.tambah_barang("Pulpen", 50))
    print(gudang.tambah_barang("Buku Tulis", 30))
    print(gudang.tambah_barang("Spidol", 10))
    print(gudang.tambah_barang("Pulpen", 20))
    print(gudang.lihat_inventori())

    print("\n[ 2. hapus_barang() ]")
    print(gudang.hapus_barang("Pulpen", 25))
    print(gudang.hapus_barang("Spidol", 10))
    print(gudang.lihat_inventori())

    print("\n[ 3. Validasi input ]")
    print(gudang.tambah_barang("Map", -5))
    print(gudang.hapus_barang("Buku Tulis", 100))
    print(gudang.hapus_barang("Laptop", 1))
    print("=" * 55)
