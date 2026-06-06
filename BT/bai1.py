#Tinh tong cac so le
n = int(input("Nhap so n: "));
tong = 0
for i in range(1, n + 1, 2):
    tong += i
print(f"Ket qua {n} la: {tong}")