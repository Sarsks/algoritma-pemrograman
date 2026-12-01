saldo = 0
jumlah_transaksi = 0

print("=== PROGRAM SIMULASI TABUNGAN ===")
print("1. Cek Saldo")
print("2. Setor Tunai")
print("3. Tarik Tunai")
print("0. Keluar")

while True:
    pilihan = int(input("\nPilih menu: "))
    
    if pilihan == 0:
        break
    elif pilihan == 1:
        print(f"Saldo saat ini: Rp{saldo}")
    elif pilihan == 2:
        nominal = int(input("Masukkan nominal setor: Rp"))
        if nominal > 0:
            saldo += nominal
            jumlah_transaksi += 1
            print(f"Setor berhasil! Saldo saat ini: Rp{saldo}")
        else:
            print("Nominal setor harus lebih dari 0.")
    elif pilihan == 3:
        nominal = int(input("Masukkan nominal tarik: Rp"))
        if nominal <= 0:
            print("Nominal tarik harus lebih dari 0.")
        elif nominal > saldo:
            print("Saldo tidak mencukupi.")
        else:
            saldo -= nominal
            jumlah_transaksi += 1
            print(f"Tarik tunai berhasil! Saldo saat ini: Rp{saldo}")
    else:
        print("Pilihan tidak tersedia.")

print("\n=== REKAP AKHIR ===")
print(f"Total transaksi berhasil: {jumlah_transaksi}")
print(f"Saldo akhir: Rp{saldo}")
print("Program selesai.")