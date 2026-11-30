# Modul 1 Variabel, Tipe Data, dan Array & Modul 4 Function dan Method & Modul 5 OOP 1
class TempatMakan:
    def __init__(self, nama, alamat, kategori, harga, gambar):
        self.nama = nama
        self.alamat = alamat
        self.kategori = kategori
        self.harga = harga
        self.gambar = gambar

    def tampilan_info(self):
        return (
            f"Nama: {self.nama}\n"
            f"Alamat: {self.alamat}\n"
            f"Kategori: {self.kategori}\n"
            f"Harga: {self.harga}\n"
        )