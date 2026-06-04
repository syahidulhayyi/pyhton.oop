
class Rekening:
    def __init__(self, nama, nis, saldo_awal):
        self.nama = nama        # nama pemilik rekening
        self.nis = nis          # nomor induk santri
        self.__saldo = saldo_awal  
        # __saldo itu PRIVATE
        # tanda "__" bikin variabel ini gak bisa diakses langsung dari luar class

  
    @property
    def saldo(self):
        # ini cara aman buat liat saldo
        # jadi orang luar gak bisa ubah, cuma bisa lihat
        return self.__saldo

    
    def setor(self, jumlah):
        # validasi biar gak bisa setor angka negatif
        if jumlah > 0:
            self.__saldo += jumlah   # tambah saldo
            print("Setor berhasil.")
        else:
            print("Jumlah harus lebih dari 0.")

    
    def tarik(self, jumlah):
        # cek dulu jumlahnya valid atau nggak
        if jumlah <= 0:
            print("Jumlah gak valid.")
        elif jumlah > self.__saldo:
            # ini bagian penting, cegah saldo minus
            print("Saldo gak cukup.")
        else:
            self.__saldo -= jumlah   # kurangi saldo
            print("Penarikan berhasil.")
