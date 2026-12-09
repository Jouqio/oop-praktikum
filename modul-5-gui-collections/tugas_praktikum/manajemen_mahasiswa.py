"""Tugas Praktikum Modul 5 - Aplikasi GUI Sistem Manajemen Mahasiswa."""

import os
import tkinter as tk
from tkinter import messagebox, ttk
from typing import Optional

JURUSAN = ("Teknik Informatika", "Sistem Informasi", "Teknik Elektro")
FILE_EKSPOR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "data_mahasiswa.txt")


class Mahasiswa:
    """Data seorang mahasiswa."""

    def __init__(self, nim: str, nama: str, jurusan: str,
                 ipk: float) -> None:
        """Inisialisasi atribut nim, nama, jurusan, dan ipk."""
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def info(self) -> str:
        """Kembalikan informasi mahasiswa dalam satu baris."""
        return (f"{self.nim:<11}{self.nama:<22}{self.jurusan:<20}"
                f"{self.ipk:.2f}")

    def update_ipk(self, ipk_baru: float) -> None:
        """Perbarui IPK setelah divalidasi."""
        self.ipk = DataMahasiswa.validasi_ipk(str(ipk_baru))


class DataMahasiswa:
    """Kumpulan objek Mahasiswa dalam dictionary dengan NIM sebagai key."""

    def __init__(self) -> None:
        """Inisialisasi dictionary kosong."""
        self.data: dict[str, Mahasiswa] = {}

    # ---------- validasi ----------
    @staticmethod
    def validasi_ipk(teks: str) -> float:
        """Ubah teks menjadi IPK 0.00-4.00 atau lempar ValueError."""
        teks = teks.strip().replace(",", ".")
        if not teks:
            raise ValueError("IPK belum diisi.")
        try:
            ipk = float(teks)
        except ValueError:
            raise ValueError(f"IPK '{teks}' bukan angka.") from None
        if not 0.0 <= ipk <= 4.0:
            raise ValueError("IPK harus di antara 0.00 dan 4.00.")
        return round(ipk, 2)

    def validasi(self, nim: str, nama: str, jurusan: str,
                 ipk: str) -> Mahasiswa:
        """Periksa seluruh input dan kembalikan objek Mahasiswa."""
        nim, nama = nim.strip(), nama.strip()
        if not nim or not nama or not jurusan:
            raise ValueError("NIM, Nama, dan Jurusan wajib diisi.")
        if not nim.isdigit():
            raise ValueError("NIM hanya boleh berisi angka.")
        return Mahasiswa(nim, nama, jurusan, self.validasi_ipk(ipk))

    # ---------- CRUD ----------
    def tambah(self, mhs: Mahasiswa) -> None:
        """Create: tambah mahasiswa baru; NIM tidak boleh ganda."""
        if mhs.nim in self.data:
            raise KeyError(f"NIM {mhs.nim} sudah terdaftar.")
        self.data[mhs.nim] = mhs

    def update(self, mhs: Mahasiswa) -> None:
        """Update: ganti data mahasiswa yang NIM-nya sudah ada."""
        if mhs.nim not in self.data:
            raise KeyError(f"NIM {mhs.nim} tidak ditemukan.")
        lama = self.data[mhs.nim]
        lama.nama, lama.jurusan = mhs.nama, mhs.jurusan
        lama.update_ipk(mhs.ipk)

    def hapus(self, nim: str) -> Mahasiswa:
        """Delete: hapus mahasiswa berdasarkan NIM."""
        if nim not in self.data:
            raise KeyError(f"NIM {nim} tidak ditemukan.")
        return self.data.pop(nim)

    def semua(self) -> list[Mahasiswa]:
        """Read: kembalikan semua mahasiswa urut NIM."""
        return sorted(self.data.values(), key=lambda m: m.nim)

    def cari(self, kata: str) -> list[Mahasiswa]:
        """Cari berdasarkan NIM atau nama (tidak peka huruf besar)."""
        kata = kata.strip().lower()
        return [m for m in self.semua()
                if kata in m.nim or kata in m.nama.lower()]

    def filter_jurusan(self, jurusan: str) -> list[Mahasiswa]:
        """Kembalikan mahasiswa pada jurusan tertentu."""
        return [m for m in self.semua() if m.jurusan == jurusan]

    # ---------- fitur tambahan ----------
    def rata_rata_ipk(self) -> float:
        """Hitung rata-rata IPK semua mahasiswa."""
        if not self.data:
            return 0.0
        return sum(m.ipk for m in self.data.values()) / len(self.data)

    def ipk_tertinggi(self) -> list[Mahasiswa]:
        """Kembalikan mahasiswa dengan IPK tertinggi (bisa lebih dari 1)."""
        if not self.data:
            return []
        tertinggi = max(m.ipk for m in self.data.values())
        return [m for m in self.semua() if m.ipk == tertinggi]

    def ekspor(self, path: str) -> int:
        """Simpan seluruh data ke file teks; kembalikan jumlah baris."""
        with open(path, "w", encoding="utf-8") as file:
            file.write("DATA MAHASISWA\n")
            file.write(f"{'NIM':<11}{'Nama':<22}{'Jurusan':<20}IPK\n")
            file.write("-" * 57 + "\n")
            for mhs in self.semua():
                file.write(mhs.info() + "\n")
            file.write("-" * 57 + "\n")
            file.write(f"Jumlah mahasiswa : {len(self.data)}\n")
            file.write(f"Rata-rata IPK    : {self.rata_rata_ipk():.2f}\n")
        return len(self.data)


class AplikasiMahasiswa:
    """GUI sistem manajemen mahasiswa."""

    def __init__(self, root: tk.Tk) -> None:
        """Susun frame input, tombol CRUD, pencarian, filter, dan tabel."""
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("760x560")
        self.db = DataMahasiswa()

        # Frame input data mahasiswa
        frame_input = tk.LabelFrame(root, text="Data Mahasiswa", padx=10,
                                    pady=6)
        frame_input.pack(fill=tk.X, padx=10, pady=(10, 4))
        self.entry_nim = self.buat_entry(frame_input, "NIM", 0, 0)
        self.entry_nama = self.buat_entry(frame_input, "Nama", 0, 2)
        tk.Label(frame_input, text="Jurusan").grid(row=1, column=0,
                                                   sticky=tk.W, pady=3)
        self.combo_jurusan = ttk.Combobox(frame_input, values=JURUSAN,
                                          state="readonly", width=25)
        self.combo_jurusan.grid(row=1, column=1, padx=6, pady=3)
        self.entry_ipk = self.buat_entry(frame_input, "IPK", 1, 2)

        # Tombol CRUD
        frame_crud = tk.Frame(root)
        frame_crud.pack(fill=tk.X, padx=10, pady=4)
        for teks, aksi in (("Tambah", self.tambah),
                           ("Tampilkan Semua", self.tampilkan_semua),
                           ("Update", self.update), ("Hapus", self.hapus),
                           ("Bersihkan Form", self.bersihkan_form)):
            tk.Button(frame_crud, text=teks, width=14,
                      command=aksi).pack(side=tk.LEFT, padx=3)

        # Pencarian dan filter
        frame_cari = tk.LabelFrame(root, text="Pencarian dan Filter",
                                   padx=10, pady=6)
        frame_cari.pack(fill=tk.X, padx=10, pady=4)
        tk.Label(frame_cari, text="NIM / Nama").grid(row=0, column=0)
        self.entry_cari = tk.Entry(frame_cari, width=20)
        self.entry_cari.grid(row=0, column=1, padx=5)
        tk.Button(frame_cari, text="Cari",
                  command=self.cari).grid(row=0, column=2, padx=(0, 18))
        tk.Label(frame_cari, text="Jurusan").grid(row=0, column=3)
        self.combo_filter = ttk.Combobox(
            frame_cari, values=("Semua Jurusan",) + JURUSAN,
            state="readonly", width=20)
        self.combo_filter.current(0)
        self.combo_filter.grid(row=0, column=4, padx=5)
        self.combo_filter.bind("<<ComboboxSelected>>", self.filter)

        # Treeview daftar mahasiswa
        kolom = ("NIM", "Nama", "Jurusan", "IPK")
        self.tree = ttk.Treeview(root, columns=kolom, show="headings",
                                 height=10)
        for nama, lebar in zip(kolom, (110, 230, 190, 70)):
            self.tree.heading(nama, text=nama)
            self.tree.column(nama, width=lebar,
                             anchor=tk.CENTER if nama in ("NIM", "IPK")
                             else tk.W)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=4)
        self.tree.bind("<<TreeviewSelect>>", self.isi_form)

        # Fitur tambahan
        frame_statistik = tk.Frame(root)
        frame_statistik.pack(fill=tk.X, padx=10, pady=(2, 10))
        tk.Button(frame_statistik, text="Rata-rata IPK",
                  command=self.tampil_rata_rata).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_statistik, text="IPK Tertinggi",
                  command=self.tampil_tertinggi).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_statistik, text="Ekspor ke TXT",
                  command=self.ekspor).pack(side=tk.LEFT, padx=3)
        self.label_status = tk.Label(frame_statistik, fg="#1a5fb4")
        self.label_status.pack(side=tk.RIGHT)

    # ---------- helper ----------
    @staticmethod
    def buat_entry(parent: tk.Misc, label: str, baris: int,
                   kolom: int) -> tk.Entry:
        """Buat pasangan Label dan Entry dalam grid."""
        tk.Label(parent, text=label).grid(row=baris, column=kolom,
                                          sticky=tk.W, pady=3)
        entry = tk.Entry(parent, width=28)
        entry.grid(row=baris, column=kolom + 1, padx=6, pady=3)
        return entry

    def isi_tabel(self, daftar: list[Mahasiswa], keterangan: str) -> None:
        """Tampilkan daftar mahasiswa di Treeview."""
        self.tree.delete(*self.tree.get_children())
        for mhs in daftar:
            self.tree.insert("", tk.END, iid=mhs.nim,
                             values=(mhs.nim, mhs.nama, mhs.jurusan,
                                     f"{mhs.ipk:.2f}"))
        self.label_status.config(text=f"{keterangan}: {len(daftar)} data")

    def ambil_form(self) -> Optional[Mahasiswa]:
        """Validasi isi form; tampilkan pesan jika tidak valid."""
        try:
            return self.db.validasi(self.entry_nim.get(),
                                    self.entry_nama.get(),
                                    self.combo_jurusan.get(),
                                    self.entry_ipk.get())
        except ValueError as error:
            messagebox.showerror("Input Tidak Valid", str(error))
            return None

    def isi_form(self, _event: object = None) -> None:
        """Salin baris yang dipilih ke form untuk diedit."""
        pilihan = self.tree.selection()
        if not pilihan:
            return
        mhs = self.db.data[pilihan[0]]
        self.bersihkan_form()
        self.entry_nim.insert(0, mhs.nim)
        self.entry_nama.insert(0, mhs.nama)
        self.combo_jurusan.set(mhs.jurusan)
        self.entry_ipk.insert(0, f"{mhs.ipk:.2f}")

    def bersihkan_form(self) -> None:
        """Kosongkan seluruh input form."""
        for entry in (self.entry_nim, self.entry_nama, self.entry_ipk):
            entry.delete(0, tk.END)
        self.combo_jurusan.set("")

    # ---------- CRUD ----------
    def tambah(self) -> None:
        """Create: tambahkan mahasiswa dari form."""
        mhs = self.ambil_form()
        if mhs is None:
            return
        try:
            self.db.tambah(mhs)
        except KeyError as error:
            messagebox.showerror("Gagal", error.args[0])
            return
        self.bersihkan_form()
        self.tampilkan_semua()

    def tampilkan_semua(self) -> None:
        """Read: tampilkan semua mahasiswa."""
        self.combo_filter.current(0)
        self.isi_tabel(self.db.semua(), "Semua mahasiswa")

    def update(self) -> None:
        """Update: perbarui data mahasiswa berdasarkan NIM di form."""
        mhs = self.ambil_form()
        if mhs is None:
            return
        try:
            self.db.update(mhs)
        except KeyError as error:
            messagebox.showerror("Gagal", error.args[0])
            return
        self.tampilkan_semua()
        messagebox.showinfo("Sukses", f"Data NIM {mhs.nim} diperbarui.")

    def hapus(self) -> None:
        """Delete: hapus mahasiswa yang dipilih setelah konfirmasi."""
        pilihan = self.tree.selection()
        if not pilihan:
            messagebox.showwarning("Peringatan",
                                   "Pilih mahasiswa yang akan dihapus!")
            return
        mhs = self.db.data[pilihan[0]]
        if messagebox.askyesno("Konfirmasi",
                               f"Hapus {mhs.nama} ({mhs.nim})?"):
            self.db.hapus(mhs.nim)
            self.bersihkan_form()
            self.tampilkan_semua()

    def cari(self) -> None:
        """Cari mahasiswa berdasarkan NIM atau nama."""
        kata = self.entry_cari.get()
        if not kata.strip():
            messagebox.showwarning("Peringatan", "Isi kata kunci pencarian!")
            return
        hasil = self.db.cari(kata)
        self.isi_tabel(hasil, f"Hasil cari '{kata.strip()}'")
        if not hasil:
            messagebox.showinfo("Pencarian", "Data tidak ditemukan.")

    def filter(self, _event: object = None) -> None:
        """Filter tabel berdasarkan jurusan yang dipilih."""
        jurusan = self.combo_filter.get()
        if jurusan == "Semua Jurusan":
            self.tampilkan_semua()
        else:
            self.isi_tabel(self.db.filter_jurusan(jurusan), jurusan)

    # ---------- fitur tambahan ----------
    def tampil_rata_rata(self) -> None:
        """Tampilkan rata-rata IPK semua mahasiswa."""
        if not self.db.data:
            messagebox.showwarning("Peringatan", "Belum ada data.")
            return
        messagebox.showinfo(
            "Rata-rata IPK",
            f"Rata-rata IPK {len(self.db.data)} mahasiswa: "
            f"{self.db.rata_rata_ipk():.2f}")

    def tampil_tertinggi(self) -> None:
        """Tampilkan mahasiswa dengan IPK tertinggi."""
        terbaik = self.db.ipk_tertinggi()
        if not terbaik:
            messagebox.showwarning("Peringatan", "Belum ada data.")
            return
        teks = "\n".join(f"{m.nama} ({m.nim}) - {m.ipk:.2f}"
                         for m in terbaik)
        messagebox.showinfo("IPK Tertinggi", teks)

    def ekspor(self) -> None:
        """Ekspor data ke file teks."""
        if not self.db.data:
            messagebox.showwarning("Peringatan", "Belum ada data.")
            return
        try:
            jumlah = self.db.ekspor(FILE_EKSPOR)
        except OSError as error:
            messagebox.showerror("Gagal", f"File tidak bisa ditulis: {error}")
            return
        messagebox.showinfo("Ekspor Berhasil",
                            f"{jumlah} data disimpan ke\n{FILE_EKSPOR}")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiMahasiswa(root)
    root.mainloop()
