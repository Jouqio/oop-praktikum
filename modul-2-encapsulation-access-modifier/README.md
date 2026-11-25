# Praktikum PBO – Modul 2: Encapsulation & Access Modifier

**Nama:** Syauqi Nuzul Abdi  
**NIM:** 202512042  
**Program Studi:** Teknik Informatika – STITEK Bontang

Berisi seluruh Latihan Praktikum dan Tugas Praktikum Modul 2: encapsulation, parameter `self`, access modifier (public, protected, private), getter/setter, dan relasi antar class (association, aggregation, composition).

## Struktur Folder

```
modul-2-encapsulation-access-modifier/
├── README.md
├── latihan_1_encapsulation/
│   └── encapsulation.py       # Contoh modul + method classify()
├── latihan_2_konsep_self/
│   └── konsep_self.py         # MataKuliah + jumlah_mahasiswa()
├── latihan_3_access_modifier/
│   ├── access_modifier.py     # Contoh modul: class ProgramStudi
│   └── mahasiswa.py           # Latihan: nim/nama public, semester protected, IPK private
├── latihan_4_relasi/
│   └── relasi.py              # 3 prodi, mata kuliah, nilai, rata_rata(), report_program()
└── tugas_praktikum/
    └── perpustakaan.py        # Tugas: Buku, Anggota, Peminjaman, Perpustakaan
```

## Cara Menjalankan

Butuh Python 3.9+ tanpa library tambahan. Jalankan dari folder `modul-2-encapsulation-access-modifier`:

```bash
python latihan_1_encapsulation/encapsulation.py
python latihan_2_konsep_self/konsep_self.py
python latihan_3_access_modifier/access_modifier.py
python latihan_3_access_modifier/mahasiswa.py
python latihan_4_relasi/relasi.py
python tugas_praktikum/perpustakaan.py
```

## Pemenuhan Kriteria Penilaian Tugas

| Aspek (Bobot)              | Pemenuhan di `tugas_praktikum/perpustakaan.py`                                                                                                                                                                                                                                                              |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Struktur Class (20%)       | `Buku` (public `judul`, `penulis`, `kode_buku`; protected `_stok`; private `__lokasi_rak`), `Anggota` (public `id_anggota`, `nama`; protected `_maks_pinjam`; private `__status_aktif`; `daftar_peminjaman`), `Peminjaman` (`kode_buku`, `tanggal_pinjam`, `tanggal_kembali`, `status`), dan `Perpustakaan` |
| Implementasi Methods (30%) | `get_lokasi_rak`/`set_lokasi_rak`, `tambah_stok`, `kurangi_stok`, `get_status`/`set_status`, `pinjam_buku`, `kembalikan_buku`, `info_peminjaman`                                                                                                                                                            |
| Relasi                     | Buku ↔ Peminjaman (association), Anggota ↔ Peminjaman (aggregation), Perpustakaan ↔ Buku (composition)                                                                                                                                                                                                      |
| Instansiasi Object (20%)   | 3 buku, 2 anggota, anggota 1 pinjam 2 buku, anggota 2 pinjam 1 buku, lalu pengembalian buku                                                                                                                                                                                                                 |
| Kerapihan Kode (15%)       | PEP 8, type hints, docstring, kode uji di `if __name__ == "__main__":`                                                                                                                                                                                                                                      |
| Dokumentasi (15%)          | Output: informasi buku & stok, informasi anggota, daftar peminjaman tiap anggota + analisis di bawah                                                                                                                                                                                                        |

## Poin Analisis untuk Laporan

**Latihan 1 – Encapsulation**

- `__gpa` hanya bisa dibaca lewat `get_gpa()` dan diubah lewat `set_gpa()`, sehingga nilai di luar 0.0–4.0 ditolak dan GPA tetap konsisten.
- `classify()` membaca `self.__gpa` dari dalam class; atribut private tetap bebas dipakai oleh method milik class itu sendiri.

**Latihan 2 – Parameter self**

- `self` menunjuk ke objek yang sedang memanggil method. `mk1.tambah_mahasiswa()` mengisi `mk1.mahasiswa`, sedangkan `mk2` punya daftar sendiri.
- `jumlah_mahasiswa()` memakai `self.mahasiswa` sehingga setiap mata kuliah menghitung pesertanya masing-masing (3 dan 2).

**Latihan 3 – Access Modifier**

- Public (`nim`, `nama`) bebas diakses. Protected (`_semester`) masih bisa diakses dari luar karena hanya konvensi. Private (`__ipk`) memicu `AttributeError` karena Python melakukan _name mangling_ menjadi `_Mahasiswa__ipk`.
- Getter dan setter menjadi jalur resmi untuk membaca dan mengubah data; setter memvalidasi nilai (IPK 4.8 dan semester 0 ditolak).

**Latihan 4 – Relasi Antar Class**

- Composition: `Universitas.buat_program()` membuat objek `ProgramStudi` di dalamnya.
- Aggregation: `MataKuliah` dibuat di luar lalu ditambahkan ke `ProgramStudi`, sehingga bisa tetap ada tanpa prodi.
- Association: objek `Nilai` hanya mencatat `kode_mk`, tanpa memiliki objek `MataKuliah`.
- `rata_rata()` menghitung semua nilai mahasiswa, sedangkan `report_program()` hanya menghitung nilai pada mata kuliah prodi tersebut (Budi: 83.67 total, 81.5 di Teknik Informatika).

**Tugas – Perpustakaan**

- Stok dan lokasi rak dilindungi; stok hanya berubah lewat `kurangi_stok()` saat dipinjam dan `tambah_stok()` saat dikembalikan.
- `pinjam_buku()` memeriksa status aktif, batas `_maks_pinjam`, dan ketersediaan stok sebelum peminjaman dicatat.
- Peminjaman yang sudah dikembalikan tetap tersimpan di `daftar_peminjaman` dengan status "Dikembalikan" sebagai riwayat.
