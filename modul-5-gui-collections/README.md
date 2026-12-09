# Praktikum PBO – Modul 5: GUI & Collections

**Nama:** Syauqi Nuzul Abdi  
**NIM:** 202512042  
**Program Studi:** Teknik Informatika – STITEK Bontang

Berisi seluruh Latihan Praktikum dan Tugas Praktikum Modul 5: list of objects, dictionary of objects, GUI Tkinter, OOP dalam GUI, dan integrasi GUI dengan collections of objects.

## Struktur Folder

```
modul-5-gui-collections/
├── README.md
├── latihan_1_list_objects/
│   ├── collections_objects.py   # Contoh modul: list of objects Mahasiswa
│   └── buku_list.py             # Latihan: list 5 Buku + cari berdasarkan penulis
├── latihan_2_dictionary_objects/
│   ├── dictionary_objects.py    # Contoh modul: dictionary of objects Produk
│   └── pelanggan.py             # Latihan: dictionary Pelanggan (tambah, hapus, cari)
├── latihan_3_gui_dasar/
│   ├── gui_dasar.py             # Contoh modul: Label, Entry, Button
│   └── gui_latihan.py           # Latihan: tampilkan isi Entry + tombol hapus
├── latihan_4_oop_gui/
│   ├── kalkulator_gui.py        # Contoh modul: kalkulator
│   └── konversi_suhu.py         # Latihan: Celsius ke Fahrenheit + validasi
├── latihan_5_integrasi_gui/
│   ├── manajemen_buku_gui.py    # Contoh modul: manajemen buku
│   └── todo_list.py             # Latihan: to-do list (tambah, edit, hapus, tandai selesai)
├── tugas_praktikum/
│   └── manajemen_mahasiswa.py   # Tugas: sistem manajemen mahasiswa (CRUD, cari, filter, ekspor)
└── alat_screenshot/
    └── ambil_screenshot.py      # Alat bantu: screenshot otomatis semua GUI (Windows)
```

## Cara Menjalankan

Butuh Python 3.9+ dengan Tkinter (sudah bawaan Python untuk Windows). Jalankan dari folder `modul-5-gui-collections`:

```bash
python latihan_1_list_objects/buku_list.py
python latihan_2_dictionary_objects/pelanggan.py
python latihan_3_gui_dasar/gui_latihan.py
python latihan_4_oop_gui/konversi_suhu.py
python latihan_5_integrasi_gui/todo_list.py
python tugas_praktikum/manajemen_mahasiswa.py
```

Screenshot semua aplikasi GUI dapat diambil otomatis dengan `python alat_screenshot/ambil_screenshot.py`. Hasilnya tersimpan di folder `screenshots/`.

## Pemenuhan Kriteria Penilaian Tugas

| Aspek (Bobot) | Pemenuhan di `tugas_praktikum/manajemen_mahasiswa.py` |
|---|---|
| Struktur Class OOP (20%) | `Mahasiswa` (nim, nama, jurusan, ipk; `info()`, `update_ipk()`), `DataMahasiswa` (logika data), `AplikasiMahasiswa` (GUI) |
| Collections Implementation (15%) | `dict[str, Mahasiswa]` dengan NIM sebagai key; tambah, hapus, cari, tampilkan semua, filter jurusan |
| GUI Design dan Functionality (25%) | Frame input, tombol CRUD, pencarian NIM/Nama, filter jurusan (Combobox), Treeview, tombol statistik |
| CRUD Operations (20%) | Create (Tambah), Read (Tampilkan Semua, klik baris), Update, Delete (dengan konfirmasi) |
| Error Handling dan Validation (10%) | Field wajib, NIM angka, NIM tidak boleh ganda, IPK 0.00–4.00, data tidak ditemukan, gagal tulis file |
| Dokumentasi (10%) | Screenshot setiap fitur dan penjelasan kode di laporan |

Fitur tambahan: rata-rata IPK, mahasiswa dengan IPK tertinggi, dan ekspor data ke `data_mahasiswa.txt`.
