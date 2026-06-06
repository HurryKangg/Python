#Tich n giai thua
def giaithua(n):
    if n < 0:
        return "Giai thua khong chua so am"
    ketqua = 1
    for i in range(1, n + 1):
        ketqua *= i
    return ketqua
try:
    nhapso = int(input("Nhap so: "))
    kq = giaithua(nhapso)
    print(f"Ket qua giai thua: {kq}")
except ValueError:
    print("Loi vui long nhap lai")