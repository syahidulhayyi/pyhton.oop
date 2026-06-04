from order import Order

# ===== PARENT LAYANAN =====
class Layanan:
    def hitung_harga(self, berat):
        pass


# ===== CHILD LAYANAN (POLYMORPHISM) =====
class CuciKering(Layanan):
    def hitung_harga(self, berat):
        return berat * 5000


class Gosok(Layanan):
    def hitung_harga(self, berat):
        return berat * 3000


class PaketKilat(Layanan):
    def hitung_harga(self, berat):
        return berat * 8000


# ===== CLASS LAUNDRY =====
class Laundry:
    def __init__(self):
        self.daftar_order = []

    def tambah_order(self, order: Order):
        self.daftar_order.append(order)

    def cek_order(self, nama):
        ditemukan = False
        for order in self.daftar_order:
            if nama.lower() == order.nama.lower():
                print(f"Nama: {order.nama}")
                print(f"Layanan: {type(order.layanan).__name__}")
                print(f"Total: Rp {order.total}")
                print(f"Status: {order.status}")
                ditemukan = True

        if not ditemukan:
            print("Order tidak ditemukan.")

    def update_status(self, nama, status_baru):
        for order in self.daftar_order:
            if nama.lower() == order.nama.lower():
                order.update_status(status_baru)
                print("Status berhasil diupdate.")
                return
        print("Order tidak ditemukan.")
