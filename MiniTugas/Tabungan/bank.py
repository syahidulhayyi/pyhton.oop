from rekening import Rekening

class Bank:
    def __init__(self):
        # list buat nyimpen semua rekening
        self.daftar_rekening = []

    def buka_rekening(self, nama, nis, saldo_awal):
        # bikin objek rekening baru
        rekening = Rekening(nama, nis, saldo_awal)
        self.daftar_rekening.append(rekening)
        print("Rekening berhasil dibuat.")

    def cari_rekening(self, nis):
        # nyari rekening berdasarkan NIS
        for rekening in self.daftar_rekening:
            if rekening.nis == nis:
                return rekening  # kalau ketemu, balikin objeknya
        return None  # kalau gak ketemu
