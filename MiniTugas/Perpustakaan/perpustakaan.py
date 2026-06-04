from buku import Buku  # ngambil class Buku dari file buku.py

class Perpustakaan:
    def __init__(self):
        # ini list buat nampung semua buku
        self.daftar_buku: list[Buku] = []

    def tambah_buku(self, buku: Buku):
        # masukin objek buku ke daftar
        self.daftar_buku.append(buku)

    def cari_buku(self, keyword: str):
        # buat nyari buku berdasarkan judul atau kategori
        ditemukan = False  # penanda kalo ada buku yg ketemu

        for buku in self.daftar_buku:  # looping semua buku
            # cek keyword ada di judul atau kategori
            if keyword.lower() in buku.judul.lower() or keyword.lower() in buku.kategori.lower():
                print(f"Judul: {buku.judul} | Kategori: {buku.kategori} | Stok: {buku.stok}")
                ditemukan = True

        if not ditemukan:
            print("Buku tidak ditemukan.")

    def pinjam_buku(self, judul: str):
        # buat minjem buku

        for buku in self.daftar_buku:
            if judul.lower() in buku.judul.lower():  # cocokin judul
                
                if buku.kurangi_stok():  # manggil method dari class Buku
                    print("Buku berhasil dipinjam.")
                else:
                    print("Stok habis, tidak bisa dipinjam.")
                return  # stop looping

        print("Buku tidak ditemukan.")

    def kembalikan_buku(self, judul: str):
        # buat balikin buku

        for buku in self.daftar_buku:
            if judul.lower() in buku.judul.lower():
                buku.tambah_stok()  # nambah stok
                print("Buku berhasil dikembalikan.")
                return

        print("Buku tidak ditemukan.")
