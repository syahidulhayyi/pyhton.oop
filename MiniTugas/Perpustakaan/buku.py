class Buku:  #cetakan buat bikin objek buku
    def __init__(self, judul: str, kategori: str, stok: int):

        # __init__ ini gua panggil otomatis pas bikin buku baru
        
        self.judul = judul        
        self.kategori = kategori  
        self.__stok = stok        

    @property
    def stok(self):

        # ini biar stok bisa diliat dari luar,
        # pokoknnyaa kata bang daffa ini tuhh kayakk buat proteksi attr private gituu

        return self.__stok

    def kurangi_stok(self) -> bool:
        # ini dipake pas buku dipinjem
        
        if self.__stok > 0:       # cek dulu stoknya masih ada apa gak
            self.__stok -= 1      # kalo ada, kurangin 1
            return True           # kasih tau kalo berhasil
        return False              # kalo stok habis, gagal

    def tambah_stok(self):
        # ini dipake pas buku di balikinn
        self.__stok += 1          # nambahin stok 1
