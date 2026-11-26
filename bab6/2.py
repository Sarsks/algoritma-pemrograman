x = 5
angka = 1
jumlah_tampil = 0

angka_lewati = x + 1
angka_berhenti = x + 10

print("x =", x)
print("angka_lewati =", angka_lewati)
print("angka_berhenti =", angka_berhenti)
print("-" * 25)

while True:
    if angka == angka_berhenti:
        break

    if angka == angka_lewati:
        angka += 1
        continue

    print(angka)
    jumlah_tampil += 1
    angka += 1

print("-" * 25)
print("JumlahA angka yang ditampilkan:", jumlah_tampil)
print("Program selesai.")