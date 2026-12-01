print("=== PROGRAM REKAP NILAI ===")

totalnilai=0
lulus=0
tidak_lulus =0
n = int(input("Jumlah data: "))

if n <= 0:
    print("Jumlah data harus lebih dari 0.")
else:
    for i in range(1, n + 1):
        nilai = int(input(f"Nilai ke-{i}: "))
        totalnilai+=nilai
        if nilai >= 60:
            print("Status Lulus")
            lulus += 1
        else:
            print("Status: Belum lulus")
            tidak_lulus += 1
print(f"total nilai : {totalnilai}")
print(f"jumlah lulus :{lulus}")
print(f"jumlah tidak lulus :{tidak_lulus}")
print("Program selesai")