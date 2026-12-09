"""Latihan 3 - Exception handling pada operasi matematika."""


def ubah_ke_angka(teks: str, urutan: str) -> float:
    """Ubah teks input menjadi angka positif atau lempar ValueError."""
    if teks == "":
        raise ValueError(f"angka {urutan} kosong (hanya menekan Enter).")
    try:
        angka = float(teks)
    except ValueError:
        raise ValueError(f"angka {urutan} '{teks}' bukan angka.") from None
    if angka < 0:
        raise ValueError(f"angka {urutan} negatif ({teks}), "
                         "hanya boleh angka positif.")
    return angka


def operasi() -> None:
    """Jalankan operasi pembagian atau perkalian secara aman."""
    print("=== Operasi Matematika Aman ===")
    print("Pilih operasi:")
    print("1. Pembagian")
    print("2. Perkalian")

    pilihan = input("Masukkan pilihan (1/2): ").strip()
    x = input("Masukkan angka pertama: ").strip()
    y = input("Masukkan angka kedua: ").strip()

    try:
        a = ubah_ke_angka(x, "pertama")
        b = ubah_ke_angka(y, "kedua")

        if pilihan == "1":
            hasil = a / b       # dapat memunculkan ZeroDivisionError
        elif pilihan == "2":
            hasil = a * b
        else:
            raise ValueError("pilihan operasi tidak valid, gunakan 1 atau 2.")

    except ValueError as ve:
        print("Input salah:", ve)

    except ZeroDivisionError:
        print("Penyebut tidak boleh nol pada operasi pembagian!")

    except Exception as e:
        print("Terjadi kesalahan:", e)

    else:
        # hanya berjalan jika tidak ada error
        print(f"Hasil operasi: {hasil}")

    finally:
        print("Selesai memproses input.")


if __name__ == "__main__":
    operasi()
