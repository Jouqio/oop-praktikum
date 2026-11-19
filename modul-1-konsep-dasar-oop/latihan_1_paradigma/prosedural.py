"""Latihan 1a - Pendekatan prosedural: data dan fungsi terpisah."""


def hitung_luas_persegi(sisi: float) -> float:
    """Hitung luas persegi (sisi x sisi)."""
    return sisi * sisi


def hitung_keliling_persegi(sisi: float) -> float:
    """Hitung keliling persegi (4 x sisi)."""
    return 4 * sisi


if __name__ == "__main__":
    print("=" * 50)
    print("LATIHAN 1a - PENDEKATAN PROSEDURAL".center(50))
    print("=" * 50)

    sisi = 5
    luas = hitung_luas_persegi(sisi)
    keliling = hitung_keliling_persegi(sisi)

    print(f"Sisi persegi     : {sisi}")
    print(f"Luas persegi     : {luas}")
    print(f"Keliling persegi : {keliling}")
    print("-" * 50)
    print("Catatan: data 'sisi' terpisah dari fungsi dan harus")
    print("dikirim ulang ke setiap fungsi sebagai parameter.")
    print("=" * 50)
