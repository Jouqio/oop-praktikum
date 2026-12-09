"""Latihan 5 - Aplikasi GUI to-do list dengan list of objects Tugas."""

import tkinter as tk
from tkinter import messagebox, ttk
from typing import Optional

PRIORITAS = ("Tinggi", "Sedang", "Rendah")


class Tugas:
    """Satu tugas dengan judul, prioritas, dan status selesai."""

    def __init__(self, judul: str, prioritas: str = "Sedang") -> None:
        """Inisialisasi tugas baru dengan status belum selesai."""
        self.judul = judul
        self.prioritas = prioritas
        self.selesai = False

    def tandai(self) -> None:
        """Balik status selesai / belum selesai."""
        self.selesai = not self.selesai

    def status(self) -> str:
        """Kembalikan status tugas dalam bentuk teks."""
        return "Selesai" if self.selesai else "Belum"


class AplikasiTodo:
    """Window to-do list: tambah, edit, hapus, dan tandai selesai."""

    def __init__(self, root: tk.Tk) -> None:
        """Susun input, tombol, dan Treeview daftar tugas."""
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("560x400")

        # Collections: list of objects Tugas
        self.daftar_tugas: list[Tugas] = []

        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack(fill=tk.X)
        tk.Label(frame_input, text="Tugas:").grid(row=0, column=0,
                                                  sticky=tk.W)
        self.entry_tugas = tk.Entry(frame_input, width=38)
        self.entry_tugas.grid(row=0, column=1, padx=5, pady=4)
        tk.Label(frame_input, text="Prioritas:").grid(row=1, column=0,
                                                      sticky=tk.W)
        self.combo_prioritas = ttk.Combobox(frame_input, values=PRIORITAS,
                                            state="readonly", width=12)
        self.combo_prioritas.current(1)
        self.combo_prioritas.grid(row=1, column=1, padx=5, pady=4,
                                  sticky=tk.W)

        frame_tombol = tk.Frame(root, padx=10)
        frame_tombol.pack(fill=tk.X)
        for teks, aksi in (("Tambah", self.tambah), ("Edit", self.edit),
                           ("Hapus", self.hapus),
                           ("Tandai Selesai", self.tandai_selesai)):
            tk.Button(frame_tombol, text=teks, width=13,
                      command=aksi).pack(side=tk.LEFT, padx=4, pady=6)

        self.tree = ttk.Treeview(root, columns=("No", "Tugas", "Prioritas",
                                                "Status"),
                                 show="headings", height=10)
        for kolom, lebar in (("No", 40), ("Tugas", 280), ("Prioritas", 90),
                             ("Status", 90)):
            self.tree.heading(kolom, text=kolom)
            self.tree.column(kolom, width=lebar,
                             anchor=tk.W if kolom == "Tugas" else tk.CENTER)
        self.tree.tag_configure("selesai", foreground="gray")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=(4, 6))
        self.tree.bind("<<TreeviewSelect>>", self.isi_form)

        self.label_ringkasan = tk.Label(root, anchor=tk.W, padx=10)
        self.label_ringkasan.pack(fill=tk.X, pady=(0, 8))
        self.refresh()

    # ---------- helper ----------
    def indeks_terpilih(self) -> Optional[int]:
        """Kembalikan indeks tugas yang dipilih di Treeview."""
        pilihan = self.tree.selection()
        return int(pilihan[0]) if pilihan else None

    def refresh(self) -> None:
        """Tampilkan ulang seluruh isi list ke Treeview."""
        self.tree.delete(*self.tree.get_children())
        for i, tugas in enumerate(self.daftar_tugas):
            self.tree.insert("", tk.END, iid=str(i),
                             values=(i + 1, tugas.judul, tugas.prioritas,
                                     tugas.status()),
                             tags=("selesai",) if tugas.selesai else ())
        jumlah_selesai = sum(t.selesai for t in self.daftar_tugas)
        self.label_ringkasan.config(
            text=f"Total {len(self.daftar_tugas)} tugas, "
                 f"{jumlah_selesai} selesai")

    def isi_form(self, _event: object = None) -> None:
        """Salin tugas yang dipilih ke form agar mudah diedit."""
        indeks = self.indeks_terpilih()
        if indeks is None:
            return
        tugas = self.daftar_tugas[indeks]
        self.entry_tugas.delete(0, tk.END)
        self.entry_tugas.insert(0, tugas.judul)
        self.combo_prioritas.set(tugas.prioritas)

    def ambil_judul(self) -> Optional[str]:
        """Ambil judul dari Entry; tampilkan peringatan jika kosong."""
        judul = self.entry_tugas.get().strip()
        if not judul:
            messagebox.showwarning("Peringatan", "Nama tugas belum diisi!")
            return None
        return judul

    # ---------- fitur ----------
    def tambah(self) -> None:
        """Tambahkan objek Tugas baru ke list."""
        judul = self.ambil_judul()
        if judul is None:
            return
        self.daftar_tugas.append(Tugas(judul, self.combo_prioritas.get()))
        self.entry_tugas.delete(0, tk.END)
        self.refresh()

    def edit(self) -> None:
        """Ubah judul dan prioritas tugas yang dipilih."""
        indeks = self.indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas yang diedit!")
            return
        judul = self.ambil_judul()
        if judul is None:
            return
        tugas = self.daftar_tugas[indeks]
        tugas.judul = judul
        tugas.prioritas = self.combo_prioritas.get()
        self.refresh()
        messagebox.showinfo("Sukses", "Tugas berhasil diperbarui.")

    def hapus(self) -> None:
        """Hapus tugas yang dipilih dari list."""
        indeks = self.indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas yang dihapus!")
            return
        tugas = self.daftar_tugas.pop(indeks)
        self.entry_tugas.delete(0, tk.END)
        self.refresh()
        messagebox.showinfo("Sukses", f"Tugas '{tugas.judul}' dihapus.")

    def tandai_selesai(self) -> None:
        """Ubah status tugas yang dipilih menjadi selesai atau belum."""
        indeks = self.indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ditandai!")
            return
        self.daftar_tugas[indeks].tandai()
        self.refresh()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodo(root)
    root.mainloop()
