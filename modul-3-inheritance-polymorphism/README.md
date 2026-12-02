# Praktikum PBO – Modul 3: Inheritance & Polymorphism

**Nama:** Syauqi Nuzul Abdi  
**NIM:** 202512042  
**Program Studi:** Teknik Informatika – STITEK Bontang

Berisi seluruh Latihan Praktikum dan Tugas Praktikum Modul 3: inheritance, `super()`, method overriding, polymorphism, duck typing, dan composition.

## Struktur Folder

```
modul-3-inheritance-polymorphism/
├── README.md
├── latihan_1_inheritance/
│   ├── inheritance.py     # Contoh modul: Kendaraan dan Mobil
│   └── person.py          # Latihan: Person dan Mahasiswa dengan super()
├── latihan_2_overriding/
│   ├── override.py        # Contoh modul: Hewan, Kucing, Anjing
│   └── bentuk.py          # Latihan: Bentuk, Persegi, Lingkaran
├── latihan_3_duck_typing/
│   ├── duck_typing.py     # Contoh modul: Burung dan Pesawat
│   └── perangkat.py       # Latihan: Laptop, Smartphone, tes_nyala()
├── latihan_4_composition/
│   ├── composition.py     # Contoh modul: Mobil memiliki Mesin
│   └── buku.py            # Latihan: Buku memiliki Penulis
└── tugas_praktikum/
    └── karyawan.py        # Tugas: Karyawan, Manager, Programmer, Departemen
```

## Cara Menjalankan

Butuh Python 3.9+ tanpa library tambahan. Jalankan dari folder `modul-3-inheritance-polymorphism`:

```bash
python latihan_1_inheritance/inheritance.py
python latihan_1_inheritance/person.py
python latihan_2_overriding/override.py
python latihan_2_overriding/bentuk.py
python latihan_3_duck_typing/duck_typing.py
python latihan_3_duck_typing/perangkat.py
python latihan_4_composition/composition.py
python latihan_4_composition/buku.py
python tugas_praktikum/karyawan.py
```

## Pemenuhan Kriteria Penilaian Tugas

| Aspek (Bobot) | Pemenuhan di `tugas_praktikum/karyawan.py` |
|---|---|
| Struktur Class (20%) | `Manager(Karyawan)` dan `Programmer(Karyawan)` (inheritance); `Departemen` memiliki list objek Karyawan (composition) |
| Implementasi Methods (30%) | `super().__init__()` di constructor turunan; `info_gaji()` dan `gaji_total()` di-override, memakai `super().info_gaji()` dan `super().gaji_total()`; `tambah_karyawan()` dan `tampilkan_karyawan()` |
| Instansiasi Object (20%) | 2 Manager dan 2 Programmer ditambahkan ke departemen, lalu info gaji semua karyawan ditampilkan |
| Polymorphism & Duck Typing (15%) | `tampilkan_karyawan()` memanggil `info_gaji()` untuk semua jenis karyawan; `cetak_slip()` juga menerima `Freelancer` yang bukan turunan Karyawan |
| Dokumentasi (15%) | Output per bagian dan analisis di laporan |
