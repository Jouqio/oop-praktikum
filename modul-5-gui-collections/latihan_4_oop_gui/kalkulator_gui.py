"""Latihan 4 - Contoh modul: kalkulator GUI berbasis class."""

import tkinter as tk


class Kalkulator:
    """Kalkulator sederhana dengan tombol angka dan operator."""

    def __init__(self, root: tk.Tk) -> None:
        """Susun layar dan tombol-tombol kalkulator."""
        self.root = root
        self.root.title("Kalkulator Sederhana")
        # Modul: 300x400; diperbesar agar 4 kolom tombol tidak terpotong.
        self.root.geometry("410x470")

        # Variabel untuk menyimpan input
        self.expression = ""

        # Text Display
        self.display = tk.Entry(root, font=("Arial", 18), bd=10,
                                relief=tk.RIDGE, justify=tk.RIGHT)
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        # Tombol-tombol kalkulator
        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "=", "+",
            "C",
        ]

        row_val = 1
        col_val = 0

        for button in buttons:
            if button == "=":
                tk.Button(root, text=button, font=("Arial", 14), width=8,
                          height=2, command=self.hitung).grid(
                    row=row_val, column=col_val, padx=5, pady=5)
            elif button == "C":
                tk.Button(root, text=button, font=("Arial", 14), width=8,
                          height=2, command=self.hapus).grid(
                    row=row_val, column=col_val, padx=5, pady=5,
                    columnspan=4, sticky="we")
            else:
                aksi = lambda b=button: self.tekan_tombol(b)  # noqa: E731
                tk.Button(root, text=button, font=("Arial", 14), width=8,
                          height=2, command=aksi).grid(
                    row=row_val, column=col_val, padx=5, pady=5)

            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

    def tekan_tombol(self, nilai: str) -> None:
        """Tambahkan angka atau operator ke ekspresi."""
        self.expression += str(nilai)
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)

    def hitung(self) -> None:
        """Hitung ekspresi; tampilkan Error jika ekspresi tidak valid."""
        try:
            hasil = eval(self.expression)
            self.display.delete(0, tk.END)
            self.display.insert(0, str(hasil))
            self.expression = str(hasil)
        except Exception:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")
            self.expression = ""

    def hapus(self) -> None:
        """Kosongkan ekspresi dan layar."""
        self.expression = ""
        self.display.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    kalkulator = Kalkulator(root)
    root.mainloop()
