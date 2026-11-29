import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

from data.data_tempat_makan import daftar_tempat_makan

# Warna aplikasi KEDip
BG = "#F3F6FA"
DARK_BLUE = "#29364F"
BLUE = "#637A9B"
LIGHT_BLUE = "#B9C8D9"
WHITE = "#FFFFFF"
TEXT = "#29364F"
GRAY = "#777777"
BORDER = "#DCE3EB"


# Fungsi menampilkan detail tempat makan
def tampilkan_detail(tempat):
    informasi = (
        f"Nama: {tempat.nama}\n\n"
        f"Alamat: {tempat.alamat}\n\n"
        f"Kategori: {tempat.kategori}\n\n"
        f"Harga: {tempat.harga}"
    )

    messagebox.showinfo("Detail Tempat Makan", informasi)


# Fungsi menampilkan kartu tempat makan
def tampilkan_kartu(data):
    for widget in frame_kartu.winfo_children():
        widget.destroy()

    if not data:
        tk.Label(
            frame_kartu,
            text="Tempat makan tidak ditemukan.",
            font=("Arial", 11),
            bg=BG,
            fg=GRAY
        ).pack(pady=30)
        return

    for indeks, tempat in enumerate(data):
        baris = indeks // 2
        kolom = indeks % 2

        kartu = tk.Frame(
            frame_kartu,
            bg=WHITE,
            padx=16,
            pady=16,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        kartu.grid(
            row=baris,
            column=kolom,
            padx=8,
            pady=8,
            sticky="nsew"
        )

                # Menampilkan foto tempat makan
        try:
            gambar = Image.open(tempat.gambar)

                # Menyesuaikan ukuran foto tanpa mengubah proporsi
            gambar.thumbnail((300, 180))

            foto = ImageTk.PhotoImage(gambar)

            label_gambar = tk.Label(
                kartu,
                image=foto,
                bg=WHITE
            )
            label_gambar.image = foto
            label_gambar.pack(anchor="w", pady=(0, 10))

        except FileNotFoundError:
            tk.Label(
                kartu,
                text="Foto tidak ditemukan",
                font=("Arial", 9),
                bg=WHITE,
                fg=GRAY,
                height=8
            ).pack(anchor="w")

        tk.Label(
            kartu,
            text=tempat.kategori,
            font=("Arial", 9),
            bg=WHITE,
            fg=BLUE
        ).pack(anchor="w")

        tk.Label(
            kartu,
            text=tempat.nama,
            font=("Arial", 12, "bold"),
            bg=WHITE,
            fg=TEXT,
            wraplength=300,
            justify="left"
        ).pack(anchor="w", pady=(8, 6))

        tk.Label(
            kartu,
            text=tempat.alamat,
            font=("Arial", 9),
            bg=WHITE,
            fg=GRAY,
            wraplength=300,
            justify="left"
        ).pack(anchor="w", pady=3)

        tk.Label(
            kartu,
            text=tempat.harga,
            font=("Arial", 10, "bold"),
            bg=WHITE,
            fg=BLUE
        ).pack(anchor="w", pady=(10, 12))

        tk.Button(
            kartu,
            text="Lihat Detail",
            font=("Arial", 9, "bold"),
            bg=BLUE,
            fg=WHITE,
            activebackground=DARK_BLUE,
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            command=lambda t=tempat: tampilkan_detail(t)
        ).pack(anchor="e", ipadx=10, ipady=5)

    frame_kartu.grid_columnconfigure(0, weight=1)
    frame_kartu.grid_columnconfigure(1, weight=1)


# Fungsi pencarian dan filter kategori
def proses_pencarian():
    kata_kunci = entry_pencarian.get().strip().lower()
    kategori = pilihan_kategori.get()

    hasil = []

    for tempat in daftar_tempat_makan:
        cocok_nama = kata_kunci in tempat.nama.lower()

        cocok_kategori = (
            kategori == "Semua Kategori"
            or tempat.kategori.lower() == kategori.lower()
        )

        if cocok_nama and cocok_kategori:
            hasil.append(tempat)

    tampilkan_kartu(hasil)


# Membuat jendela utama
root = tk.Tk()
root.title("KEDip - Kuliner di Sekitar UNDIP")
root.geometry("950x750")
root.minsize(750, 600)
root.configure(bg=BG)



# Header aplikasi
header = tk.Frame(
    root,
    bg=DARK_BLUE,
    padx=30,
    pady=12
)

header.pack(fill="x")

# Memuat gambar logo KEDip
logo_kedip = tk.PhotoImage(
    file="images/logo_kedip.png"
)

# Memperkecil ukuran logo
logo_kedip = logo_kedip.subsample(13,13)

# Membuat wadah logo dan tulisan
header_konten = tk.Frame(
    header,
    bg=DARK_BLUE
)

header_konten.pack(anchor="w")

# Menampilkan logo
tk.Label(
    header_konten,
    image=logo_kedip,
    bg=DARK_BLUE
).pack(side="left", padx=(0, 15))

# Menampilkan tulisan KEDip
header_teks = tk.Frame(
    header_konten,
    bg=DARK_BLUE
)

header_teks.pack(side="left")

tk.Label(
    header_teks,
    text="KEDip.",
    font=("Century Gothic", 25, "bold"),
    bg=DARK_BLUE,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    header_teks,
    text="Kuliner di Sekitar UNDIP",
    font=("Century Gothic", 12),
    bg=DARK_BLUE,
    fg="#DCE3EB"
).pack(anchor="w")

# Bagian utama
konten = tk.Frame(
    root,
    bg=BG,
    padx=30,
    pady=22
)

konten.pack(fill="both", expand=True)

# Area pencarian
area_pencarian = tk.Frame(konten, bg=BG)
area_pencarian.pack(fill="x", pady=(0, 15))

entry_pencarian = tk.Entry(
    area_pencarian,
    font=("Arial", 10),
    bg=WHITE,
    fg=TEXT,
    relief="flat",
    bd=0,
    highlightthickness=0
)

entry_pencarian.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=9,
    padx=(0, 8)
)

entry_pencarian.bind(
    "<Return>",
    lambda event: proses_pencarian()
)

tk.Button(
    area_pencarian,
    text="Cari",
    font=("Arial", 10, "bold"),
    bg=BLUE,
    fg=WHITE,
    activebackground=DARK_BLUE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=proses_pencarian
).pack(side="right", ipadx=18, ipady=7)


# Filter kategori
pilihan_kategori = tk.StringVar(
    value="Semua Kategori"
)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TCombobox",
    padding=6,
    fieldbackground=WHITE,
    background=WHITE
)

menu_kategori = ttk.Combobox(
    konten,
    textvariable=pilihan_kategori,
    values=[
        "Semua Kategori",
        "Warung Makan",
        "Coffee",
        "Fast Food"
    ],
    state="readonly",
    font=("Arial", 10)
)

menu_kategori.pack(anchor="w", pady=(0, 20))


# Judul hasil pencarian
tk.Label(
    konten,
    text="Rekomendasi Tempat Makan",
    font=("Arial", 14, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w", pady=(0, 8))


# Area kartu tempat makan dengan scrollbar
area_scroll = tk.Frame(konten, bg=BG)
area_scroll.pack(fill="both", expand=True)

canvas = tk.Canvas(
    area_scroll,
    bg=BG,
    highlightthickness=0
)

scrollbar = ttk.Scrollbar(
    area_scroll,
    orient="vertical",
    command=canvas.yview
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

frame_kartu = tk.Frame(
    canvas,
    bg=BG
)

window_kartu = canvas.create_window(
    (0, 0),
    window=frame_kartu,
    anchor="nw"
)


# Mengatur area scroll
def atur_scroll(event):
    canvas.configure(
        scrollregion=canvas.bbox("all")
    )


frame_kartu.bind(
    "<Configure>",
    atur_scroll
)


# Menyesuaikan lebar kartu
def atur_lebar(event):
    canvas.itemconfigure(
        window_kartu,
        width=event.width
    )


canvas.bind(
    "<Configure>",
    atur_lebar
)


# Scroll menggunakan roda mouse
def scroll_mouse(event):
    canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )


canvas.bind_all(
    "<MouseWheel>",
    scroll_mouse
)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


# Menampilkan seluruh tempat makan saat aplikasi dibuka
tampilkan_kartu(daftar_tempat_makan)

# Menjalankan aplikasi
root.mainloop()