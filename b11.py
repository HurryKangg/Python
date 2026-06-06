#Chương trình tính giai thừa của một số nguyên sử dụng vòng lặp
def giai_thua(n):
    if n < 0:
        return "Giai thừa không xác định số âm"
    ket_qua = 1
    for i in range(1, n + 1):
        ket_qua *= i
    return ket_qua
#Nhập số nguyên duyên tử người dùng
try:
    so = int(input("Nhập một số nguyên dương: "))
    if so < 0:
        print("Giai thừa không xác định cho số âm")
    else:
        print(f"Giai thừa của só {so} là: {giai_thua(so)}")
except ValueError:
    print("Vui lòng nhập lại số")