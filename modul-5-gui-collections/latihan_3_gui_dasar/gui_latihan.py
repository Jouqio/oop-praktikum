"""Latihan 3 - GUI dengan Label, Entry, tombol Tampilkan, dan tombol Hapus."""

import tkinter as tk
from tkinter import messagebox


class AplikasiPesan:
    """Aplikasi untuk menampilkan dan menghapus isi Entry."""

    def __init__(self, root: tk.Tk) -> None:
        """Susun Label, Entry, dan dua Button di dalam window."""
        self.root = root
        self.root.title("Latihan GUI Dasar")
        self.root.geometry("360x210")

        self.label = tk.Label(root, text="Tulis pesan Anda di bawah ini:",
                              font=("Arial", 12))
        self.label.pack(pady=(18, 8))

        self.entry = tk.Entry(root, width=36, font=("Arial", 11))
        self.entry.pack(pady=6)

        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=14)
        self.tombol_tampil = tk.Button(frame_tombol, text="Tampilkan",
                                       width=12, command=self.tampilkan)
        self.tombol_tampil.grid(row=0, column=0, padx=6)
        self.tombol_hapus = tk.Button(frame_tombol, text="Hapus", width=12,
                                      command=self.hapus)
        self.tombol_hapus.grid(row=0, column=1, padx=6)

        self.status = tk.Label(root, text="", fg="gray")
        self.status.pack()

    def tampilkan(self) -> None:
        """Tampilkan isi Entry di messagebox; tolak jika kosong."""
        isi = self.entry.get().strip()
        if isi:
            messagebox.showinfo("Isi Entry", f"Anda menulis:\n\n{isi}")
        else:
            messagebox.showwarning("Peringatan", "Entry masih kosong!")

    def hapus(self) -> None:
        """Kosongkan Entry dan kembalikan kursor ke Entry."""
        self.entry.delete(0, tk.END)
        self.entry.focus_set()
        self.status.config(text="Isi Entry sudah dihapus.")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPesan(root)
    root.mainloop()
