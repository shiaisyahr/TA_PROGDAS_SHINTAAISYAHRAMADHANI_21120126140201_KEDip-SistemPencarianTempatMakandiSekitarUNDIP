
import tkinter as tk
from tkinter import ttk

from data.data_tempat_makan import daftar_tempat_makan


# Membuat jendela utama
root = tk.Tk()
root.title("KEDip - Kenali Kuliner Dekat UNDIP")
root.geometry("800x600")
root.configure(bg="#F5F5F5")


# Judul aplikasi
judul = tk.Label(
    root,
    text="KEDip",
    font=("Arial", 24, "bold"),
    bg="#F5F5F5",
    fg="#333333"
)
judul.pack(pady=(25, 5))


# Deskripsi aplikasi
deskripsi = tk.Label(
    root,
    text="Kuliner Sekitar UNDIP",
    font=("Arial", 12),
    bg="#F5F5F5",
    fg="#666666"
)
deskripsi.pack()


# Menjalankan aplikasi
root.mainloop()