from perpustakaan import Perpustakaan
from buku import Buku

def main():
    perpustakaan = Perpustakaan()  # bikin objek perpustakaan

    # ini data awal bukunya
    perpustakaan.tambah_buku(Buku("Tauhid Dasar", "Aqidatuna", 3))
    perpustakaan.tambah_buku(Buku("Fikih Sunnah", "Fathul a'li", 2))
    perpustakaan.tambah_buku(Buku("Nahwu Wadhih", "Baina yadaik", 1))
    perpustakaan.tambah_buku(Buku("Siroh Nabawiyah", "Sejarah", 4))
    perpustakaan.tambah_buku(Buku("Hadits Arbain", "Hadits", 5))

    while True:  # looping terus sampe user pilih keluar
        print("\n=== MENU PERPUSTAKAAN ===")
        print("1. Cari Buku")
        print("2. Pinjam Buku")
        print("3. Kembalikan Buku")
        print("4. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            keyword = input("Masukkan judul/kategori: ")
            perpustakaan.cari_buku(keyword)

        elif pilihan == "2":
            judul = input("Masukkan judul buku: ")
            perpustakaan.pinjam_buku(judul)

        elif pilihan == "3":
            judul = input("Masukkan judul buku: ")
            perpustakaan.kembalikan_buku(judul)

        elif pilihan == "4":
            print("Keluar dari sistem.")
            break  # keluar dari while

        else:
            print("Menu tidak valid!")

if __name__ == "__main__":
    main()  # jalanin program
 