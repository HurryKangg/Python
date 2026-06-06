#Viết chương trình tìm tổng số của một số
def tinh_tong_so(n):
    #đảm bảo n là số dương dùng hàm abs
    n = abs(n)
    tong = 0
    while n > 0:
        tong += n % 10
        n //= 10
    return tong
try:
    nhap_so = int(input("Nhập số nguyên vào: "))
    print(f"Tổng số của số nguyên {nhap_so} là: {tinh_tong_so(nhap_so)}")
except ValueError:
    print("Vui lòng nhập số")