# ===== CLASS ORDER =====
class Order:
    def __init__(self, nama, berat, layanan):
        self.nama = nama
        self.berat = berat
        self.layanan = layanan
        self.status = "Diterima"
        self.__total = self.layanan.hitung_harga(self.berat)  # hitung otomatis

    @property
    def total(self):
        return self.__total  # biar cuma bisa diliat

    def update_status(self, status_baru):
        self.status = status_baru
