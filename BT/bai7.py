def soluong(mathang):
    if mathang < 10:
        dongia = 12
    elif 10 <= mathang <= 99:
        dongia = 10
    else:
        dongia = 7
    return mathang * dongia
try:
    nhapmathang = int(input("NHap so luong mat hang: "))
    kq = soluong(nhapmathang)
    print(f"Tong chi phi {nhapmathang} mat hang: {kq}$")
except ValueError:
    print("Nhap lai mat hang")