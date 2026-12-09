"""Latihan 4 - Contoh modul: custom exception UmurTidakValidError."""


class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""


def set_umur(umur: int) -> int:
    """Kembalikan umur jika valid, atau lempar UmurTidakValidError."""
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur > 150:
        raise UmurTidakValidError("Umur terlalu besar, periksa kembali "
                                  "input.")
    return umur


if __name__ == "__main__":
    try:
        u = int(input("Masukkan umur: "))
        umur = set_umur(u)
    except ValueError:
        print("Input harus berupa bilangan bulat!")
    except UmurTidakValidError as e:
        print(e)
    else:
        print("Umur berhasil disimpan:", umur)
