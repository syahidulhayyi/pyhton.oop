from bank import Bank

def main():
    bank = Bank()  

    while True:
        print("\n=== TABUNGAN DIGITAL SANTRI ===")
        print("1. Buka Rekening")
        print("2. Setor Tunai")
        print("3. Tarik Tunai")
        print("4. Cek Saldo")
        print("5. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            nama = input("Nama: ")
            nis = input("NIS: ")
            saldo_awal = float(input("Saldo Awal: "))
            bank.buka_rekening(nama, nis, saldo_awal)

        elif pilihan == "2":
            nis = input("Masukkan NIS: ")
            rekening = bank.cari_rekening(nis)
            if rekening:
                jumlah = float(input("Jumlah setor: "))
                rekening.setor(jumlah)
            else:
                print("Rekening tidak ditemukan.")

        elif pilihan == "3":
            nis = input("Masukkan NIS: ")
            rekening = bank.cari_rekening(nis)
            if rekening:
                jumlah = float(input("Jumlah tarik: "))
                rekening.tarik(jumlah)
            else:
                print("Rekening tidak ditemukan.")

        elif pilihan == "4":
            nis = input("Masukkan NIS: ")
            rekening = bank.cari_rekening(nis)
            if rekening:
                # akses saldo lewat property (cara aman) by: bang daffa
                print(f"Saldo saat ini: Rp {rekening.saldo}")
            else:
                print("Rekening tidak ditemukan.")

        elif pilihan == "5":
            print("Keluar dari sistem.")
            break

        else:
            print("Menu gak valid.")


if __name__ == "__main__":
    main()
