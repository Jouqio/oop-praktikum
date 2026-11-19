# Praktikum PBO – Modul 1: Konsep Dasar OOP

**Nama:** Syauqi Nuzul Abdi  
**NIM:** 202512042  
**Program Studi:** Teknik Informatika – STITEK Bontang

Berisi seluruh Latihan Praktikum dan Tugas Praktikum Modul 1: Class, Object, Constructor, Class & Instance Attribute, dan Instance Method.

## Struktur Folder

```
modul-1-konsep-dasar-oop/
├── README.md
├── latihan_1_paradigma/
│   ├── prosedural.py              # Contoh modul: pendekatan prosedural
│   └── oop.py                     # Contoh modul: pendekatan OOP
├── latihan_2_class_object/
│   ├── class_object.py            # Contoh modul: class Mahasiswa
│   └── dosen.py                   # Latihan: class Dosen
├── latihan_3_constructor_atribut/
│   ├── constructor_atribut.py     # Contoh modul: class Buku
│   └── kendaraan.py               # Latihan: class Kendaraan
├── latihan_4_instance_methods/
│   ├── instance_methods.py        # Contoh modul: class BankAccount
│   └── manajer_inventori.py       # Latihan: class ManajerInventori
└── tugas_praktikum/
    └── mahasiswa.py               # Tugas: class Mahasiswa
```

## Cara Menjalankan

Butuh Python 3.9+ tanpa library tambahan. Setiap file berdiri sendiri:

```bash
python latihan_1_paradigma/prosedural.py
python latihan_1_paradigma/oop.py
python latihan_2_class_object/class_object.py
python latihan_2_class_object/dosen.py
python latihan_3_constructor_atribut/constructor_atribut.py
python latihan_3_constructor_atribut/kendaraan.py
python latihan_4_instance_methods/instance_methods.py
python latihan_4_instance_methods/manajer_inventori.py
python tugas_praktikum/mahasiswa.py
```

## Pemenuhan Kriteria Penilaian Tugas

| Aspek (Bobot) | Pemenuhan di `tugas_praktikum/mahasiswa.py` |
|---|---|
| Struktur Class (20%) | `class Mahasiswa`; instance attribute `nama`, `nim`, `jurusan`, `ipk`; class attribute `universitas = "STITEK Bontang"` |
| Implementasi Methods (30%) | `__init__(self, nama, nim, jurusan, ipk=0.0)`, `perkenalan_diri()`, `update_ipk(ipk_baru)`, `predikat_kelulusan()`; keempat predikat muncul di output |
| Instansiasi Object (20%) | 3 object dengan data berbeda; `mhs3` memakai default `ipk=0.0`; semua method dipanggil |
| Kerapihan Kode (15%) | PEP 8, type hints, docstring, kode uji di `if __name__ == "__main__":` |
| Dokumentasi (15%) | Output terminal per bagian untuk capture + analisis di bawah |

Catatan: IPK < 2.0 tidak diatur modul, sehingga diberi predikat `"Belum Lulus"`. IPK di luar 0.00–4.00 ditolak.

## Poin Analisis untuk Laporan

**Latihan 1 – Prosedural vs OOP**
- Prosedural: data (`sisi`) dan fungsi terpisah, sehingga data harus dikirim sebagai parameter ke setiap fungsi.
- OOP: data dan perilaku dibungkus dalam `class Persegi`. `sisi` disimpan sekali di constructor, lalu method cukup memakai `self.sisi`.
- Prosedural lebih ringkas untuk program kecil. OOP lebih terstruktur, mudah dirawat, dan bisa membuat banyak object dari satu class.

**Latihan 2 – Class dan Object**
- `Dosen` adalah cetakan (class), sedangkan `dosen1` dan `dosen2` adalah object dengan data masing-masing.
- `ajar_mata_kuliah()` menggabungkan data milik object (`self.nama`) dengan parameter dari luar (`mata_kuliah`).

**Latihan 3 – Constructor dan Atribut**
- Instance attribute (`merk`, `warna`, `tahun`) diisi lewat constructor dan berbeda di tiap object.
- Class attribute (`bahan_bakar`) dimiliki class. Mengubah `Kendaraan.bahan_bakar` berdampak ke semua object.
- `motor.bahan_bakar = "Listrik"` membuat instance attribute baru khusus `motor`, sehingga object lain dan class attribute tidak berubah.

**Latihan 4 – Instance Methods**
- Instance method mengubah data object: `tambah_barang()` dan `hapus_barang()` mengubah `self.inventori`, sedangkan `lihat_inventori()` menampilkannya.
- Stok yang berkurang sampai 0 otomatis dihapus. Input tidak valid (jumlah negatif, stok kurang, barang tidak ada) ditolak dengan pesan, tanpa error.

**Tugas – Class Mahasiswa**
- `universitas` dibuat class attribute karena sama untuk semua mahasiswa. Atribut lainnya instance attribute karena berbeda tiap mahasiswa.
- `predikat_kelulusan()` memeriksa IPK dari ambang tertinggi ke terendah, sehingga setiap IPK hanya mendapat satu predikat.
- `update_ipk()` menolak nilai di luar 0.00–4.00. IPK lama tetap tersimpan, dan predikat langsung mengikuti IPK terbaru.

## Kesimpulan

Class adalah cetakan dan object adalah wujud nyatanya. Constructor memberi nilai awal pada instance attribute. Class attribute dipakai bersama semua object, sedangkan instance method menggabungkan data dan perilaku dalam satu tempat. Hasilnya, kode lebih modular dan mudah dibaca dibanding pendekatan prosedural.
