x = 5
y = 0

print(f"X = {x}, Y = {y}\n")

print("Bagian A: Urutan naik")
for i in range(1, 10 + x + 1):
    print(i, end=" ")
print("\n")

print("Bagian B: Kelipatan 2")
for i in range(2, 2 * (5 + y) + 1, 2):
    print(i, end=" ")
print("\n")

print("Bagian C: Urutan mundur")
for i in range(10 + x, 0, -1):
    print(i, end=" ")
print()