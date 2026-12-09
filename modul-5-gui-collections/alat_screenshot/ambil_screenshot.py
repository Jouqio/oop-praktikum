"""Ambil screenshot otomatis semua aplikasi GUI Modul 5 (khusus Windows).

Jalankan dari folder modul-5-gui-collections:
    python alat_screenshot/ambil_screenshot.py

Skrip membuka setiap aplikasi, mengisi data dan menekan tombol secara
otomatis, lalu menyimpan gambar jendela serta dialognya ke folder
screenshots/. Jangan menyentuh mouse atau keyboard selama skrip berjalan
(sekitar 1-2 menit). Hanya memakai library bawaan Python.
"""

import ctypes
import ctypes.wintypes as wt
import importlib.util
import os
import struct
import sys
import threading
import time
import tkinter as tk
import zlib

if sys.platform != "win32":
    sys.exit("Skrip ini hanya untuk Windows.")

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except (AttributeError, OSError):
    ctypes.windll.user32.SetProcessDPIAware()

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
dwmapi = ctypes.windll.dwmapi
P = ctypes.c_void_p
INT = ctypes.c_int
# Deklarasi tipe agar handle 64-bit tidak terpotong (OverflowError).
for fungsi, arg, hasil in (
        (user32.GetForegroundWindow, [], wt.HWND),
        (user32.GetDC, [wt.HWND], wt.HDC),
        (user32.ReleaseDC, [wt.HWND, wt.HDC], INT),
        (user32.IsWindowVisible, [wt.HWND], wt.BOOL),
        (user32.GetWindowRect, [wt.HWND, P], wt.BOOL),
        (user32.PostMessageW, [wt.HWND, wt.UINT, wt.WPARAM, wt.LPARAM],
         wt.BOOL),
        (user32.SetWindowPos, [wt.HWND, wt.HWND, INT, INT, INT, INT,
                               wt.UINT], wt.BOOL),
        (gdi32.CreateCompatibleDC, [wt.HDC], wt.HDC),
        (gdi32.CreateCompatibleBitmap, [wt.HDC, INT, INT], wt.HBITMAP),
        (gdi32.SelectObject, [wt.HDC, P], P),
        (gdi32.BitBlt, [wt.HDC, INT, INT, INT, INT, wt.HDC, INT, INT,
                        wt.DWORD],
         wt.BOOL),
        (gdi32.GetDIBits, [wt.HDC, wt.HBITMAP, wt.UINT, wt.UINT, P, P,
                           wt.UINT], INT),
        (gdi32.DeleteObject, [P], wt.BOOL),
        (gdi32.DeleteDC, [wt.HDC], wt.BOOL),
        (dwmapi.DwmGetWindowAttribute, [wt.HWND, wt.DWORD, P, wt.DWORD],
         ctypes.c_long)):
    fungsi.argtypes, fungsi.restype = arg, hasil

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "screenshots")
IDOK, IDYES = 1, 6
WM_COMMAND = 0x0111
jumlah = [0]
aktif = [None]


# ---------------------------------------------------------------- gambar
def simpan_png(path, lebar, tinggi, rgb):
    """Tulis data RGB mentah menjadi file PNG (tanpa library luar)."""
    baris = b"".join(b"\x00" + bytes(rgb[y * lebar * 3:(y + 1) * lebar * 3])
                     for y in range(tinggi))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", lebar, tinggi,
                                           8, 2, 0, 0, 0)))
        f.write(chunk(b"IDAT", zlib.compress(baris, 9)))
        f.write(chunk(b"IEND", b""))


class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [("biSize", wt.DWORD), ("biWidth", wt.LONG),
                ("biHeight", wt.LONG), ("biPlanes", wt.WORD),
                ("biBitCount", wt.WORD), ("biCompression", wt.DWORD),
                ("biSizeImage", wt.DWORD), ("biXPelsPerMeter", wt.LONG),
                ("biYPelsPerMeter", wt.LONG), ("biClrUsed", wt.DWORD),
                ("biClrImportant", wt.DWORD)]


def ambil(kiri, atas, kanan, bawah):
    """Salin area layar; kembalikan (lebar, tinggi, data RGB)."""
    w, h = kanan - kiri, bawah - atas
    layar = user32.GetDC(None)
    mem = gdi32.CreateCompatibleDC(layar)
    bmp = gdi32.CreateCompatibleBitmap(layar, w, h)
    gdi32.SelectObject(mem, bmp)
    gdi32.BitBlt(mem, 0, 0, w, h, layar, kiri, atas, 0x00CC0020 | 0x40000000)
    info = BITMAPINFOHEADER(ctypes.sizeof(BITMAPINFOHEADER), w, -h, 1, 32,
                            0, 0, 0, 0, 0, 0)
    buf = ctypes.create_string_buffer(w * h * 4)
    gdi32.GetDIBits(mem, bmp, 0, h, ctypes.addressof(buf),
                    ctypes.addressof(info), 0)
    gdi32.DeleteObject(bmp)
    gdi32.DeleteDC(mem)
    user32.ReleaseDC(None, layar)
    bgra = buf.raw
    rgb = bytearray(w * h * 3)
    rgb[0::3], rgb[1::3], rgb[2::3] = bgra[2::4], bgra[1::4], bgra[0::4]
    return w, h, rgb


def simpan(nama, w, h, rgb):
    simpan_png(os.path.join(OUT, nama + ".png"), w, h, rgb)
    jumlah[0] += 1
    print(f"  [{jumlah[0]:02d}] {nama}.png")


def potret(kiri, atas, kanan, bawah, nama):
    """Potret satu jendela."""
    simpan(nama, *ambil(kiri, atas, kanan, bawah))


def potret_dua(kotak1, kotak2, nama):
    """Potret jendela utama dan dialog, susun berdampingan (dialog di
    kanan, sejajar tengah) di atas latar putih."""
    w1, h1, rgb1 = ambil(*kotak1)
    w2, h2, rgb2 = ambil(*kotak2)
    jarak = 16
    W, H = w1 + jarak + w2, max(h1, h2)
    kanvas = bytearray(b"\xff" * (W * H * 3))
    for w, h, rgb, dx, dy in ((w1, h1, rgb1, 0, (H - h1) // 2),
                              (w2, h2, rgb2, w1 + jarak, (H - h2) // 2)):
        for y in range(h):
            awal = ((dy + y) * W + dx) * 3
            kanvas[awal:awal + w * 3] = rgb[y * w * 3:(y + 1) * w * 3]
    simpan(nama, W, H, kanvas)


def kotak(hwnd):
    """Batas jendela tanpa bayangan (DWM extended frame bounds)."""
    r = wt.RECT()
    if dwmapi.DwmGetWindowAttribute(hwnd, 9, ctypes.addressof(r),
                                    ctypes.sizeof(r)) != 0:
        user32.GetWindowRect(hwnd, ctypes.addressof(r))
    return r.left, r.top, r.right, r.bottom


def gabung(a, b):
    """Gabungkan dua kotak menjadi satu kotak yang memuat keduanya."""
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]),
            max(a[3], b[3]))


def ketik(teks):
    """Ketik huruf kecil/angka/spasi lalu tekan Enter ke jendela aktif."""
    for ch in teks.upper():
        user32.keybd_event(ord(ch), 0, 0, 0)
        user32.keybd_event(ord(ch), 0, 2, 0)          # KEYEVENTF_KEYUP
        time.sleep(0.05)
    user32.keybd_event(0x0D, 0, 0, 0)                 # VK_RETURN
    user32.keybd_event(0x0D, 0, 2, 0)


def skala_100_persen(root):
    """Atur Tk seperti tampilan Windows skala 100% agar tata letak
    sesuai ukuran window yang ditulis di kode (geometry dalam piksel)."""
    import tkinter.font as tkfont
    dpi = root.winfo_fpixels("1i")
    root.tk.call("tk", "scaling", 96 / 72)
    for nama in tkfont.names(root):
        font = tkfont.nametofont(nama, root)
        ukuran = int(font.cget("size"))
        if ukuran < 0:                       # ukuran dalam piksel
            piksel = round(-ukuran * 96 / dpi)
        else:                                # ukuran dalam poin
            piksel = round(ukuran * 96 / 72)
        font.configure(size=-max(1, piksel))
    from tkinter import ttk
    # Font standar Windows pada skala 100%: Segoe UI 9 pt.
    root.option_add("*Font", ("Segoe UI", 9))
    gaya = ttk.Style(root)
    gaya.configure(".", font=("Segoe UI", 9))
    gaya.configure("Treeview.Heading", font=("Segoe UI", 9))
    tinggi = tkfont.Font(root, family="Segoe UI", size=9).metrics("linespace")
    gaya.configure("Treeview", rowheight=tinggi + 6)


# --------------------------------------------------------------- skenario
class Skenario:
    """Menjalankan satu aplikasi GUI dan memotretnya langkah demi langkah."""

    def __init__(self, path, nama_class):
        spec = importlib.util.spec_from_file_location("app_modul",
                                                      os.path.join(BASE, path))
        modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modul)
        self.root = tk.Tk()
        skala_100_persen(self.root)
        self.app = getattr(modul, nama_class)(self.root)
        aktif[0] = self
        self.root.geometry("+80+60")
        self.root.attributes("-topmost", True)
        self.segarkan(0.8)
        self.hwnd = int(self.root.wm_frame(), 16)

    def segarkan(self, jeda=0.35):
        self.root.update()
        time.sleep(jeda)
        self.root.update()

    def foto(self, nama):
        """Potret jendela utama."""
        self.segarkan()
        potret(*kotak(self.hwnd), nama)

    def dialog(self, nama, aksi, tombol=IDOK, isian=None):
        """Jalankan aksi yang memunculkan dialog, potret, lalu tutup.

        isian: teks yang diketik jika dialog pertama berupa input
        (simpledialog); dialog hasil setelahnya juga dipotret.
        """
        self.segarkan()
        kotak_utama = kotak(self.hwnd)

        def kerja():
            tahap = [("input", isian)] if isian is not None else []
            tahap.append(("pesan", None))
            sudah = {self.hwnd}
            for urutan, (jenis, teks) in enumerate(tahap):
                hwnd = None
                for _ in range(60):
                    time.sleep(0.1)
                    fg = user32.GetForegroundWindow()
                    if fg and fg not in sudah and user32.IsWindowVisible(fg):
                        hwnd = fg
                        break
                if hwnd is None:
                    print(f"  ! dialog untuk {nama} tidak ditemukan")
                    return
                sudah.add(hwnd)
                time.sleep(0.4)
                # Geser dialog ke kanan jendela utama agar tidak menimpanya.
                d = kotak(hwnd)
                tinggi_utama = kotak_utama[3] - kotak_utama[1]
                y = kotak_utama[1] + (tinggi_utama - (d[3] - d[1])) // 2
                user32.SetWindowPos(hwnd, None, kotak_utama[2] + 16, y, 0, 0,
                                    0x0001 | 0x0004 | 0x0010)
                time.sleep(0.5)
                akhiran = f"_{urutan + 1}" if len(tahap) > 1 else ""
                try:
                    potret_dua(kotak_utama, kotak(hwnd), nama + akhiran)
                except Exception as error:      # dialog tetap ditutup
                    print(f"  ! gagal memotret {nama}: {error}")
                if jenis == "input":
                    ketik(teks)
                else:
                    user32.PostMessageW(hwnd, WM_COMMAND, tombol, 0)

        t = threading.Thread(target=kerja, daemon=True)
        t.start()
        aksi()
        t.join(8)
        self.segarkan()

    def diam(self, aksi):
        """Jalankan aksi yang memunculkan dialog tanpa memotret."""
        def tutup():
            for _ in range(60):
                time.sleep(0.1)
                fg = user32.GetForegroundWindow()
                if fg and fg != self.hwnd:
                    time.sleep(0.2)
                    user32.PostMessageW(fg, WM_COMMAND, IDOK, 0)
                    return
        t = threading.Thread(target=tutup, daemon=True)
        t.start()
        aksi()
        t.join(8)
        self.segarkan(0.1)

    def selesai(self):
        aktif[0] = None
        self.root.destroy()


def isi(entry, teks):
    entry.delete(0, tk.END)
    entry.insert(0, teks)


# ---------------------------------------------------------------- latihan
def gui_dasar():
    s = Skenario("latihan_3_gui_dasar/gui_dasar.py", "AplikasiGUI")
    s.foto("l3_gui_dasar_awal")
    isi(s.app.entry, "Syauqi")
    s.dialog("l3_gui_dasar_sapa", s.app.button.invoke)
    s.app.entry.delete(0, tk.END)
    s.dialog("l3_gui_dasar_kosong", s.app.button.invoke)
    s.selesai()


def gui_latihan():
    s = Skenario("latihan_3_gui_dasar/gui_latihan.py", "AplikasiPesan")
    s.foto("l3_latihan_awal")
    isi(s.app.entry, "Belajar Tkinter itu menyenangkan")
    s.foto("l3_latihan_terisi")
    s.dialog("l3_latihan_tampilkan", s.app.tombol_tampil.invoke)
    s.app.tombol_hapus.invoke()
    s.foto("l3_latihan_hapus")
    s.dialog("l3_latihan_kosong", s.app.tombol_tampil.invoke)
    s.selesai()


def kalkulator():
    s = Skenario("latihan_4_oop_gui/kalkulator_gui.py", "Kalkulator")
    for t in "125*4":
        s.app.tekan_tombol(t)
    s.foto("l4_kalkulator_input")
    s.app.hitung()
    s.foto("l4_kalkulator_hasil")
    s.app.hapus()
    for t in "9/0":
        s.app.tekan_tombol(t)
    s.app.hitung()
    s.foto("l4_kalkulator_error")
    s.selesai()


def konversi_suhu():
    s = Skenario("latihan_4_oop_gui/konversi_suhu.py", "AplikasiKonversi")
    s.foto("l4_suhu_awal")
    isi(s.app.entry_celsius, "100")
    s.app.konversi()
    s.foto("l4_suhu_100")
    isi(s.app.entry_celsius, "36,5")
    s.app.konversi()
    s.foto("l4_suhu_36")
    for teks, nama in (("", "kosong"), ("abc", "huruf"), ("-300", "minus")):
        isi(s.app.entry_celsius, teks)
        s.dialog(f"l4_suhu_{nama}", s.app.konversi)
    s.selesai()


def manajemen_buku():
    s = Skenario("latihan_5_integrasi_gui/manajemen_buku_gui.py",
                 "AplikasiManajemenBuku")
    data = [("Python Dasar", "Andi Wijaya", "2021"),
            ("Struktur Data", "Rina Sari", "2020"),
            ("OOP dengan Python", "Andi Wijaya", "2023")]
    for i, (judul, penulis, tahun) in enumerate(data):
        isi(s.app.entry_judul, judul)
        isi(s.app.entry_penulis, penulis)
        isi(s.app.entry_tahun, tahun)
        if i == 0:
            s.dialog("l5_buku_tambah", s.app.tambah_buku)
        else:
            s.diam(s.app.tambah_buku)
    s.foto("l5_buku_daftar")
    s.dialog("l5_buku_cari", s.app.cari_buku, isian="andi")
    s.app.tree.selection_set(s.app.tree.get_children()[1])
    s.dialog("l5_buku_hapus", s.app.hapus_buku)
    s.foto("l5_buku_setelah_hapus")
    s.selesai()


def todo_list():
    s = Skenario("latihan_5_integrasi_gui/todo_list.py", "AplikasiTodo")
    for judul, prioritas in (("Kerjakan laporan PBO Modul 5", "Tinggi"),
                             ("Push kode ke GitHub", "Sedang"),
                             ("Belajar untuk UAS", "Tinggi"),
                             ("Rapikan catatan kuliah", "Rendah")):
        isi(s.app.entry_tugas, judul)
        s.app.combo_prioritas.set(prioritas)
        s.app.tambah()
    s.foto("l5_todo_tambah")
    s.app.tree.selection_set("1")
    s.app.tandai_selesai()
    s.foto("l5_todo_selesai")
    s.app.tree.selection_set("2")
    s.app.isi_form()
    isi(s.app.entry_tugas, "Belajar untuk UAS PBO dan Sistem Operasi")
    s.dialog("l5_todo_edit", s.app.edit)
    s.app.tree.selection_set("3")
    s.dialog("l5_todo_hapus", s.app.hapus)
    s.app.tree.selection_remove(*s.app.tree.selection())
    s.app.entry_tugas.delete(0, tk.END)
    s.dialog("l5_todo_kosong", s.app.tambah)
    s.selesai()


# ------------------------------------------------------------------ tugas
def manajemen_mahasiswa():
    s = Skenario("tugas_praktikum/manajemen_mahasiswa.py",
                 "AplikasiMahasiswa")
    a = s.app

    def form(nim, nama, jurusan, ipk):
        isi(a.entry_nim, nim)
        isi(a.entry_nama, nama)
        a.combo_jurusan.set(jurusan)
        isi(a.entry_ipk, ipk)

    s.foto("t01_awal")
    form("202512042", "Syauqi Nuzul Abdi", "Teknik Informatika", "3.72")
    s.foto("t02_form_terisi")
    a.tambah()
    for data in (("202512015", "Dewi Lestari", "Sistem Informasi", "3.45"),
                 ("202512031", "Rizky Ramadhan", "Teknik Informatika",
                  "3.60"),
                 ("202512008", "Andi Pratama", "Teknik Elektro", "3.15"),
                 ("202512027", "Siti Aminah", "Sistem Informasi", "3.88")):
        form(*data)
        a.tambah()
    s.foto("t03_tambah_5_data")

    form("202512050", "Budi Hartono", "Teknik Elektro", "4.5")
    s.dialog("t04_validasi_ipk", a.tambah)
    form("12AB", "Budi Hartono", "Teknik Elektro", "3.20")
    s.dialog("t05_validasi_nim", a.tambah)
    form("202512015", "Budi Hartono", "Teknik Elektro", "3.20")
    s.dialog("t06_validasi_nim_ganda", a.tambah)
    form("202512050", "", "", "")
    s.dialog("t07_validasi_kosong", a.tambah)

    a.tree.selection_set("202512015")
    a.isi_form()
    s.foto("t08_pilih_untuk_update")
    isi(a.entry_ipk, "3.65")
    s.dialog("t09_update", a.update)

    isi(a.entry_cari, "dewi")
    a.cari()
    s.foto("t10_cari_nama")
    isi(a.entry_cari, "202512031")
    a.cari()
    s.foto("t11_cari_nim")
    isi(a.entry_cari, "Joko")
    s.dialog("t12_cari_tidak_ada", a.cari)

    a.entry_cari.delete(0, tk.END)
    a.bersihkan_form()
    a.combo_filter.set("Teknik Informatika")
    a.filter()
    s.foto("t13_filter_ti")
    a.combo_filter.set("Sistem Informasi")
    a.filter()
    s.foto("t14_filter_si")
    a.combo_filter.set("Semua Jurusan")
    a.tampilkan_semua()

    a.tree.selection_set("202512008")
    a.isi_form()
    s.dialog("t15_hapus_konfirmasi", a.hapus, tombol=IDYES)
    s.foto("t16_setelah_hapus")

    s.dialog("t17_rata_rata", a.tampil_rata_rata)
    s.dialog("t18_ipk_tertinggi", a.tampil_tertinggi)
    s.dialog("t19_ekspor", a.ekspor)
    s.selesai()


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    print("Mengambil screenshot... jangan sentuh mouse/keyboard.")
    for fungsi in (gui_dasar, gui_latihan, kalkulator, konversi_suhu,
                   manajemen_buku, todo_list, manajemen_mahasiswa):
        print(f"- {fungsi.__name__}")
        try:
            fungsi()
        except Exception as error:      # tetap lanjut ke aplikasi berikutnya
            print(f"  ! gagal: {type(error).__name__}: {error}")
            if aktif[0] is not None:
                aktif[0].selesai()
    print(f"\nSelesai: {jumlah[0]} screenshot tersimpan di {OUT}")
