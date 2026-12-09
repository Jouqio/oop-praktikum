"""Latihan 4 - Aplikasi GUI konversi suhu Celsius ke Fahrenheit."""

import tkinter as tk
from tkinter import messagebox

NOL_MUTLAK_C = -273.15


class KonverterSuhu:
    """Logika konversi suhu, terpisah dari tampilan GUI."""

    @staticmethod
    def validasi(teks: str) -> float:
        """Ubah teks menjadi angka Celsius atau lempar ValueError."""
        teks = teks.strip().replace(",", ".")
        if not teks:
            raise ValueError("Suhu Celsius belum diisi.")
        try:
            celsius = float(teks)
        except ValueError:
            raise ValueError(f"'{teks}' bukan angka.") from None
        if celsius < NOL_MUTLAK_C:
            raise ValueError("Suhu tidak boleh di bawah nol mutlak "
                             f"({NOL_MUTLAK_C} °C).")
        return celsius

    @staticmethod
    def ke_fahrenheit(celsius: float) -> float:
        """Rumus F = C x 9/5 + 32."""
        return celsius * 9 / 5 + 32


class AplikasiKonversi:
    """Window konversi suhu yang memakai objek KonverterSuhu."""

    def __init__(self, root: tk.Tk) -> None:
        """Susun komponen input, tombol, dan label hasil."""
        self.root = root
        self.root.title("Konversi Suhu")
        self.root.geometry("340x230")
        self.konverter = KonverterSuhu()

        tk.Label(root, text="Konversi Celsius ke Fahrenheit",
                 font=("Arial", 13, "bold")).pack(pady=(16, 10))

        frame_input = tk.Frame(root)
        frame_input.pack()
        tk.Label(frame_input, text="Celsius (°C):").grid(row=0, column=0,
                                                         padx=5)
        self.entry_celsius = tk.Entry(frame_input, width=14,
                                      font=("Arial", 12), justify=tk.RIGHT)
        self.entry_celsius.grid(row=0, column=1, padx=5)
        self.entry_celsius.bind("<Return>", lambda _e: self.konversi())

        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=12)
        tk.Button(frame_tombol, text="Konversi", width=10,
                  command=self.konversi).grid(row=0, column=0, padx=5)
        tk.Button(frame_tombol, text="Reset", width=10,
                  command=self.reset).grid(row=0, column=1, padx=5)

        self.label_hasil = tk.Label(root, text="Hasil: -",
                                    font=("Arial", 14, "bold"), fg="#1a5fb4")
        self.label_hasil.pack(pady=6)

    def konversi(self) -> None:
        """Validasi input lalu tampilkan hasil konversi."""
        try:
            celsius = self.konverter.validasi(self.entry_celsius.get())
        except ValueError as error:
            self.label_hasil.config(text="Hasil: -")
            messagebox.showerror("Input Tidak Valid", str(error))
            return
        fahrenheit = self.konverter.ke_fahrenheit(celsius)
        self.label_hasil.config(
            text=f"{celsius:g} °C = {fahrenheit:.2f} °F")

    def reset(self) -> None:
        """Kosongkan input dan hasil."""
        self.entry_celsius.delete(0, tk.END)
        self.label_hasil.config(text="Hasil: -")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKonversi(root)
    root.mainloop()
