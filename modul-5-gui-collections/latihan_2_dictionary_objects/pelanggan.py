"""Latihan 2 - Dictionary of objects Pelanggan dengan id sebagai key."""


class Pelanggan:
    """Pelanggan dengan id, nama, dan email."""

    def __init__(self, id_pelanggan: str, nama: str, email: str) -> None:
        """Inisialisasi data pelanggan."""
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self) -> str:
        """Kembalikan informasi pelanggan dalam satu baris."""
        return f"{self.id_pelanggan:<7}{self.nama:<20}{self.email}"


def tambah_pelanggan(data: dict[str, Pelanggan], pelanggan: Pelanggan) -> str:
    """Tambah pelanggan jika id belum dipakai dan email valid."""
    if pelanggan.id_pelanggan in data:
        return f"Gagal: id {pelanggan.id_pelanggan} sudah terdaftar."
    if "@" not in pelanggan.email:
        return f"Gagal: email '{pelanggan.email}' tidak valid."
    data[pelanggan.id_pelanggan] = pelanggan
    return f"Pelanggan {pelanggan.nama} ditambahkan."


def hapus_pelanggan(data: dict[str, Pelanggan], id_pelanggan: str) -> str:
    """Hapus pelanggan berdasarkan id."""
    pelanggan = data.pop(id_pelanggan, None)
    if pelanggan is None:
        return f"Gagal: id {id_pelanggan} tidak ditemukan."
    return f"Pelanggan {pelanggan.nama} dihapus."


def cari_pelanggan(data: dict[str, Pelanggan], id_pelanggan: str) -> str:
    """Cari pelanggan berdasarkan id (key dictionary)."""
    if id_pelanggan in data:
        return f"Ditemukan -> {data[id_pelanggan].info()}"
    return f"Pelanggan dengan id {id_pelanggan} tidak ditemukan."


def tampilkan_semua(data: dict[str, Pelanggan]) -> None:
    """Tampilkan seluruh pelanggan."""
    print(f"{'ID':<7}{'Nama':<20}Email")
    print("-" * 52)
    for pelanggan in data.values():
        print(pelanggan.info())
    print(f"Total: {len(data)} pelanggan")


if __name__ == "__main__":
    print("=" * 60)
    print("LATIHAN 2 - DICTIONARY OF OBJECTS PELANGGAN".center(60))
    print("=" * 60)

    pelanggan_dict: dict[str, Pelanggan] = {}

    print("[ 1. Tambah pelanggan ]")
    for p in (Pelanggan("C001", "Andi Pratama", "andi@mail.com"),
              Pelanggan("C002", "Dewi Lestari", "dewi@mail.com"),
              Pelanggan("C003", "Rizky Ramadhan", "rizky@mail.com"),
              Pelanggan("C002", "Budi", "budi@mail.com"),
              Pelanggan("C004", "Sari", "sari.mail.com")):
        print(tambah_pelanggan(pelanggan_dict, p))

    print("\n[ 2. Tampilkan seluruh pelanggan ]")
    tampilkan_semua(pelanggan_dict)

    print("\n[ 3. Cari pelanggan ]")
    print(cari_pelanggan(pelanggan_dict, "C003"))
    print(cari_pelanggan(pelanggan_dict, "C009"))

    print("\n[ 4. Hapus pelanggan ]")
    print(hapus_pelanggan(pelanggan_dict, "C001"))
    print(hapus_pelanggan(pelanggan_dict, "C009"))

    print("\n[ 5. Daftar setelah dihapus ]")
    tampilkan_semua(pelanggan_dict)
    print("=" * 60)
