# Praktikum PBO – Modul 4: Abstraction & Special Methods

**Nama:** Syauqi Nuzul Abdi  
**NIM:** 202512042  
**Program Studi:** Teknik Informatika – STITEK Bontang

Berisi seluruh Latihan Praktikum dan Tugas Praktikum Modul 4: abstract class (`abc`), special methods (dunder), exception handling (`try`/`except`/`else`/`finally`), dan custom exception.

## Struktur Folder

```
modul-4-abstraction-special-methods/
├── README.md
├── latihan_1_abstraction/
│   └── abstraction.py           # Contoh modul + class Persegi + warna PersegiPanjang
├── latihan_2_special_methods/
│   └── special_methods.py       # Contoh modul + __len__ + __eq__ + sorted()
├── latihan_3_exception_handling/
│   └── operasi_matematika.py    # Pembagian/perkalian aman (input dari user)
├── latihan_4_custom_exception/
│   ├── custom_exception.py      # Contoh modul: UmurTidakValidError
│   └── umur.py                  # UmurTerlaluMuda/TuaError, input berulang, daftar_akun()
└── tugas_praktikum/
    └── member.py                # Tugas: Pengguna (abstract), Member, PoinTidakValidError
```

## Cara Menjalankan

Butuh Python 3.9+ tanpa library tambahan. Jalankan dari folder `modul-4-abstraction-special-methods`:

```bash
python latihan_1_abstraction/abstraction.py
python latihan_2_special_methods/special_methods.py
python latihan_3_exception_handling/operasi_matematika.py
python latihan_4_custom_exception/custom_exception.py
python latihan_4_custom_exception/umur.py
python tugas_praktikum/member.py
```

Program latihan 3, latihan 4, dan tugas meminta input. Skenario uji yang dipakai di laporan:

| Program | Input |
|---|---|
| `operasi_matematika.py` | `1, 10, 2` · `1, 10, 0` · `2, 5, 4` · `1, (Enter), 2` · `2, -3, 4` · `1, abc, 2` · `3, 6, 2` |
| `custom_exception.py` | `20` · `-5` · `abc` · `200` |
| `umur.py` | `abc, -3, 3, 120, 15` · `(Enter), 25` |
| `member.py` | `(Enter), abc, -10, 150, 75` |

## Pemenuhan Kriteria Penilaian Tugas

| Aspek (Bobot) | Pemenuhan di `tugas_praktikum/member.py` |
|---|---|
| Struktur Class (20%) | Abstract class `Pengguna(ABC)` dengan abstract method `akses()`, dan satu turunan `Member` |
| Implementasi Methods (30%) | `__str__()` → "Member: Nama – Poin: X", `__add__()` menjumlahkan poin, `__len__()` panjang nama, `akses()` hak akses member |
| Instansiasi Object (20%) | 2 objek Member dari input user; ditampilkan `print()`, `m1 + m2`, `len(m1)` |
| Exception Handling & Custom Exception (15%) | Input kosong diberi pesan khusus, bukan angka ditangani `ValueError`, poin negatif melempar `PoinTidakValidError` yang ditangani di program utama |
| Dokumentasi (15%) | Output per bagian dan analisis di laporan |
