"""Latihan 4 - Custom exception umur dan pendaftaran akun."""


class UmurTidakValidError(Exception):
    """Induk semua kesalahan umur."""


class UmurTerlaluMudaError(UmurTidakValidError):
    """Dilempar jika umur kurang dari 5 tahun."""


class UmurTerlaluTuaError(UmurTidakValidError):
    """Dilempar jika umur lebih dari 100 tahun."""


class AkunTidakDiizinkanError(Exception):
    """Dilempar jika umur belum cukup untuk membuat akun."""


UMUR_MIN = 5
UMUR_MAKS = 100
UMUR_AKUN = 18


def set_umur(umur: int) -> int:
    """Kembalikan umur jika berada di rentang 5 sampai 100 tahun."""
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < UMUR_MIN:
        raise UmurTerlaluMudaError(
            f"Umur {umur} terlalu muda, minimal {UMUR_MIN} tahun.")
    if umur > UMUR_MAKS:
        raise UmurTerlaluTuaError(
            f"Umur {umur} terlalu tua, maksimal {UMUR_MAKS} tahun.")
    return umur


def input_umur() -> int:
    """Minta umur berulang kali sampai mendapat input yang valid."""
    while True:
        try:
            umur = set_umur(int(input("Masukkan umur: ")))
        except ValueError:
            print("  Input harus berupa bilangan bulat!")
        except UmurTerlaluMudaError as e:
            print(f"  [UmurTerlaluMudaError] {e}")
        except UmurTerlaluTuaError as e:
            print(f"  [UmurTerlaluTuaError] {e}")
        except UmurTidakValidError as e:
            print(f"  [UmurTidakValidError] {e}")
        else:
            print(f"  Umur berhasil disimpan: {umur}")
            return umur


def daftar_akun(umur: int) -> str:
    """Daftarkan akun hanya untuk umur 18 tahun ke atas."""
    if umur < UMUR_AKUN:
        raise AkunTidakDiizinkanError(
            f"Umur {umur} belum cukup, akun hanya untuk {UMUR_AKUN}+.")
    return f"Akun berhasil dibuat untuk pengguna berumur {umur} tahun."


if __name__ == "__main__":
    print("=" * 60)
    print("LATIHAN 4 - CUSTOM EXCEPTION UMUR".center(60))
    print("=" * 60)

    umur = input_umur()

    try:
        pesan = daftar_akun(umur)
    except AkunTidakDiizinkanError as e:
        print(f"[AkunTidakDiizinkanError] {e}")
    else:
        print(pesan)
    print("=" * 60)
