#Tich so chan
n = int(input("Nhap so n: "))
tich = 1
for i in range(2, n + 1, 2):
    tich *= i
print(f"Ket qua tich la: {tich}")