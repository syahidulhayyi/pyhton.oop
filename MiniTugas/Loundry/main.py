from loundry import Laundry, CuciKering, Gosok, PaketKilat
from order import Order

def main():
    laundry = Laundry()

    while True:
        print("\n=== MENU LAUNDRY SANTRI ===")
        print("1. Input Order")
        print("2. Cek Status")
        print("3. Update Status")
        print("4. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            nama = input("Nama Santri: ")
            berat = float(input("Berat (kg): "))

            print("1. Cuci Kering")
            print("2. Gosok")
            print("3. Paket Kilat")

            pilih = input("Pilih layanan: ")

            if pilih == "1":
                layanan = CuciKering()
            elif pilih == "2":
                layanan = Gosok()
            elif pilih == "3":
                layanan = PaketKilat()
            else:
                print("Pilihan gak valid.")
                continue

            order = Order(nama, berat, layanan)
            laundry.tambah_order(order)

            print(f"Total Bayar: Rp {order.total}")

        elif pilihan == "2":
            nama = input("Masukkan nama: ")
            laundry.cek_order(nama)

        elif pilihan == "3":
            nama = input("Nama: ")
            print("1. Sedang Dicuci")
            print("2. Selesai")

            pilih_status = input("Pilih status: ")

            if pilih_status == "1":
                laundry.update_status(nama, "Sedang Dicuci")
            elif pilih_status == "2":
                laundry.update_status(nama, "Selesai")
            else:
                print("Status gak valid.")

        elif pilihan == "4":
            print("Keluar dari sistem.")
            break

        else:
            print("Menu gak valid.")


if __name__ == "__main__":
    main()
