
jumlah_total = 0
total = 0

print("=== SISTEM PEMESANAN TIKET WISATA ===")
print("Kode | Pilihan | Tarif per tiket")
print("1    | Reguler | Rp25.000")
print("2    | Premium | Rp50.000")
print("3    | VIP     | Rp75.000")
print("0    | Selesai | -")

while True:
    kode = int(input("\nMasukkan kode pilihan: "))

    if kode == 0:
        break
    elif kode == 1:
        harga = 25000
    elif kode == 2:
        harga = 50000
    elif kode == 3:
        harga = 75000
    else:
        print("Kode tidak valid. Silakan pilih kode 0-3.")
        continue

    jumlah = int(input("Masukkan jumlah tiket: "))
    if jumlah < 1:
        print("Jumlah tiket minimal 1.")
        continue

    subtotal = harga * jumlah
    jumlah_total += jumlah
    total += subtotal
    print(f"Subtotal: Rp{subtotal}")

if total >= 150000:
    diskon = total * 10 // 100
else:
    diskon = 0

total_bayar = total - diskon

print("\n=== REKAP PEMESANAN TIKET ===")
print(f"Jumlah total tiket  : {jumlah_total}")
print(f"Total sebelum diskon: Rp{total}")
print(f"Diskon              : Rp{diskon}")
print(f"Total bayar         : Rp{total_bayar}")