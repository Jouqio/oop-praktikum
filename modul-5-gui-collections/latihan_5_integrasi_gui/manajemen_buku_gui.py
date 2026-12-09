"""Latihan 5 - Contoh modul: manajemen buku (GUI + list of objects)."""

import tkinter as tk
from tkinter import messagebox, simpledialog, ttk


class Buku:
    """Buku dengan judul, penulis, dan tahun."""

    def __init__(self, judul: str, penulis: str, tahun: str) -> None:
        """Inisialisasi data buku."""
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def to_dict(self) -> dict[str, str]:
        """Kembalikan data buku dalam bentuk dictionary."""
        return {
            "judul": self.judul,
            "penulis": self.penulis,
            "tahun": self.tahun,
        }


class AplikasiManajemenBuku:
    """Aplikasi GUI untuk menambah, menghapus, dan mencari buku."""

    def __init__(self, root: tk.Tk) -> None:
        """Susun frame input, tombol, dan Treeview."""
        self.root = root
        self.root.title("Manajemen Buku")
        self.root.geometry("600x400")

        # Collections: List untuk menyimpan objek buku
        self.daftar_buku: list[Buku] = []

        # Frame untuk input
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack()

        # Widget input
        tk.Label(frame_input, text="Judul:").grid(row=0, column=0,
                                                  sticky=tk.W)
        self.entry_judul = tk.Entry(frame_input, width=30)
        self.entry_judul.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Penulis:").grid(row=1, column=0,
                                                    sticky=tk.W)
        self.entry_penulis = tk.Entry(frame_input, width=30)
        self.entry_penulis.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Tahun:").grid(row=2, column=0,
                                                  sticky=tk.W)
        self.entry_tahun = tk.Entry(frame_input, width=30)
        self.entry_tahun.grid(row=2, column=1, padx=5, pady=5)

        # Frame untuk tombol
        frame_tombol = tk.Frame(root, padx=10, pady=10)
        frame_tombol.pack()

        tk.Button(frame_tombol, text="Tambah Buku",
                  command=self.tambah_buku).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_tombol, text="Hapus Buku",
                  command=self.hapus_buku).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_tombol, text="Cari Buku",
                  command=self.cari_buku).pack(side=tk.LEFT, padx=5)

        # Treeview untuk menampilkan daftar buku
        frame_tree = tk.Frame(root)
        frame_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.tree = ttk.Treeview(frame_tree,
                                 columns=("Judul", "Penulis", "Tahun"),
                                 show="headings")
        self.tree.heading("Judul", text="Judul")
        self.tree.heading("Penulis", text="Penulis")
        self.tree.heading("Tahun", text="Tahun")

        self.tree.column("Judul", width=250)
        self.tree.column("Penulis", width=200)
        self.tree.column("Tahun", width=100)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tree, orient=tk.VERTICAL,
                                  command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def tambah_buku(self) -> None:
        """Buat objek Buku dari input lalu tampilkan di Treeview."""
        judul = self.entry_judul.get()
        penulis = self.entry_penulis.get()
        tahun = self.entry_tahun.get()

        if judul and penulis and tahun:
            # Membuat objek buku
            buku_baru = Buku(judul, penulis, tahun)

            # Menambahkan ke list
            self.daftar_buku.append(buku_baru)

            # Menambahkan ke treeview
            self.tree.insert("", tk.END, values=(judul, penulis, tahun))

            # Mengosongkan input
            self.entry_judul.delete(0, tk.END)
            self.entry_penulis.delete(0, tk.END)
            self.entry_tahun.delete(0, tk.END)

            messagebox.showinfo("Sukses", "Buku berhasil ditambahkan!")
        else:
            messagebox.showwarning("Peringatan", "Harap isi semua field!")

    def hapus_buku(self) -> None:
        """Hapus buku yang dipilih dari list dan Treeview."""
        selected_item = self.tree.selection()
        if selected_item:
            item_data = self.tree.item(selected_item[0])
            judul = item_data["values"][0]

            # Menghapus dari list
            self.daftar_buku = [b for b in self.daftar_buku
                                if b.judul != judul]

            self.tree.delete(selected_item[0])
            messagebox.showinfo("Sukses", "Buku berhasil dihapus!")
        else:
            messagebox.showwarning("Peringatan",
                                   "Pilih buku yang akan dihapus!")

    def cari_buku(self) -> None:
        """Cari buku berdasarkan judul atau penulis."""
        pencarian = simpledialog.askstring("Cari Buku",
                                           "Masukkan judul atau penulis:")
        if pencarian:
            hasil = []
            for buku in self.daftar_buku:
                if (pencarian.lower() in buku.judul.lower()
                        or pencarian.lower() in buku.penulis.lower()):
                    hasil.append(buku)

            if hasil:
                pesan = "Buku ditemukan:\n"
                for buku in hasil:
                    pesan += f"{buku.judul} - {buku.penulis} ({buku.tahun})\n"
                messagebox.showinfo("Hasil Pencarian", pesan)
            else:
                messagebox.showinfo("Hasil Pencarian",
                                    "Tidak ditemukan buku yang sesuai.")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiManajemenBuku(root)
    root.mainloop()
