x = 5
z = 0

total_belanja = 0
jumlah_transaksi = 0

persen_diskon = 5 + x
batas_diskon = 50000 + z * 1000

print("=== PARAMETER DISKON ===")
print(f"Diskon       : {persen_diskon}%")
print(f"Batas Diskon : Rp {batas_diskon}")
print("\n=== MENU KANTIN ===")
print("1. Nasi Goreng - Rp 12.000")
print("2. Mie Goreng  - Rp 10.000")
print("3. Es Teh      - Rp 3.000")
print("4. Es Jeruk    - Rp 5.000")
print("0. Selesai")
print("=" * 27)

while True:
    pilihan = int(input("\nPilih menu (0-4): "))

    if pilihan == 0:
        break

    if pilihan == 1:
        harga = 12000
    elif pilihan == 2:
        harga = 10000
    elif pilihan == 3:
        harga = 3000
    elif pilihan == 4:
        harga = 5000
    else:
        print("Pilihan tidak valid! Silakan pilih menu 1-4 atau 0 untuk selesai.")
        continue

    jumlah = int(input("Masukkan jumlah pembelian: "))
    if jumlah < 1:
        print("Jumlah pembelian minimal 1! Transaksi dibatalkan.")
        continue

    subtotal = harga * jumlah
    total_belanja += subtotal
    jumlah_transaksi += 1
    print(f"Subtotal: Rp {subtotal}")

if total_belanja >= batas_diskon:
    diskon = total_belanja * persen_diskon // 100
else:
    diskon = 0

total_bayar = total_belanja - diskon

print("\n" + "=" * 27)
print("        NOTA PEMBAYARAN")
print("=" * 27)
print(f"Jumlah Transaksi     : {jumlah_transaksi}")
print(f"Total Sebelum Diskon : Rp {total_belanja}")
print(f"Diskon ({persen_diskon}%)         : Rp {diskon}")
print(f"Total Bayar          : Rp {total_bayar}")
print("=" * 27)
print("Program selesai.")