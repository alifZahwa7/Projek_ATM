# Program Simulasi Pengambilan Uang di ATM

# ----- Data awal -----
pin_tersimpan = "1234"
saldo = 2000000  # saldo awal Rp 2.000.000

print("=== Selamat datang di ATM ===")
input("Masukkan kartu ATM (tekan Enter)...")

# ----- Proses PIN -----
pin = input("Masukkan PIN Anda: ")

if pin != pin_tersimpan:
    print("PIN Salah! Transaksi dibatalkan.")
else:
    print("\nPIN Benar.")
    print("Menampilkan Menu ATM...")
    
    # ----- Menu -----
    print("\n=== MENU ATM ===")
    print("1. Tarik Tunai")
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        print("\n--- Tarik Tunai ---")
        nominal = int(input("Masukkan jumlah yang ingin ditarik: Rp "))

        # ----- Cek saldo -----
        if nominal > saldo:
            print("Saldo tidak cukup! Transaksi dibatalkan.")
        else:
            # ----- Proses pencairan -----
            print("\nMemproses pencairan uang...")
            saldo -= nominal
            print(f"Uang keluar: Rp {nominal}")
            print("Silakan ambil uang Anda.")

            # ----- Pilih cetak struk -----
            struk = input("Cetak struk? (y/n): ")

            if struk.lower() == 'y':
                print("\nMencetak struk transaksi...")
                print("-----------------------------")
                print("        STRUK ATM")
                print(f"Tarik Tunai : Rp {nominal}")
                print(f"Sisa Saldo  : Rp {saldo}")
                print("-----------------------------")
            else:
                print("Tidak mencetak struk.")

            print("\nKartu keluar. Silakan ambil kartu Anda.")

    else:
        print("Menu tidak tersedia.")

print("\n=== Terima kasih telah menggunakan ATM ===")


