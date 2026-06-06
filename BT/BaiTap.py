def Bai1():
    # Bài 1 tính các số lẻ
    n = int(input("Nhap so n: "));
    tong = 0
    for i in range(1, n + 1, 2):
        tong += i
    print(f"Ket qua {n} la: {tong}")
def Bai2():
    # Bài 2 Tích số chẵn
    n = int(input("Nhap so n: "))
    tich = 1
    for i in range(2, n + 1, 2):
        tich *= i
    print(f"Ket qua tich la: {tich}")
def Bai3():
    # Bài 3 Tích số lẻ
    n = int(input("Nhap so n: "))
    tich = 1
    for i in range(1, n + 1, 2):
        tich *= i
    print(f"Ket qua tich la: {tich}")
def Bai4():
    # Bài 4 Tích n giai thừa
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
def Bai5():
    # Bai 5 tinh toan  khoi tao day so (i = i * i)
    n = int(input("Nhap so n: "))
    tong = 1
    # khởi tạo danh sách rong
    d = dict()
    for i in range(1, n + 1, 1):
        d[i] = i * i
    print(d)
def Bai6():
    kq = []
    for i in range(2000, 3200):
        if i % 7 == 0 and i % 5 != 0:
            kq.append(str(i))
    print(", ".join(kq))
def Bai7():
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
def Bai8():
    def namnhuan(nam):
        if nam % 4 == 0 and nam % 100 != 0 or nam % 400 == 0:
            return True
        else:
            return False

    try:
        nhap_nam = int(input("Nhập năm: "))
        if namnhuan(nhap_nam):
            print(f"{nhap_nam} là năm nhuận")
        else:
            print(f"{nhap_nam} là năm không nhuận")
    except ValueError:
        print("Vui lòng nhập lại năm")
def Bai9_Dang1_HCM():
    chieu_dai = int(input("Nhap chieu dai: "))
    chieu_rong = int(input("Nhap chieu rong: "))
    for i in range(chieu_rong):
        print("*" * chieu_dai)
def Bai10_Dang2_HCM():
    chieu_dai = int(input("Nhap chieu dai: "))
    chieu_rong = int(input("Nhap chieu rong: "))
    for i in range(chieu_rong):
        if i == 0 or i == chieu_rong - 1:
            print("*" * chieu_dai)
        else:
            khoangtrang = " " * (chieu_dai - 2)
            print("*" + khoangtrang + "*")
def main():
    while True:
        print("\n======= DANH SÁCH BÀI TẬP =======")
        print("Bài 1 tính các số lẻ")
        print("Bài 2 Tích số chẵn")
        print("Bài 3 Tích số lẻ")
        print("Bài 4 Tích n giai thừa")
        print("Bai 5 tinh toan  khoi tao day so (i = i * i)")
        print("Bài 6 Chuỗi số chía hết cho 7 và không phải bội số 5")
        print("Bài 7 Bài toán tính số tiền")
        print("Bài 8 Bai toan nam nhuan")
        print("Bài 9 Bài toán vẽ hình chữ nhật dạng 1")
        print("Bài 10 Bài toán vẽ hình chữ nhật dạng 2")
        print("0. thoát khỏi chương trình")
        lua_chon = input("Chọn số thứ tự bài muốn chạy (0-9): ")

        if lua_chon == '1':
            Bai1()
        elif lua_chon == '2':
            Bai2()
        elif lua_chon == '3':
            Bai3()
        elif lua_chon == '4':
            Bai4()
        elif lua_chon == '5':
            Bai5()
        elif lua_chon == '6':
            Bai6()
        elif lua_chon == '7':
            Bai7()
        elif lua_chon == '8':
            Bai8()
        elif lua_chon == '9':
            Bai9_Dang1_HCM()
        elif lua_chon == '10':
            Bai9_Dang2_HCM()
        elif lua_chon == '0':
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại!")

# Chạy chương trình chính
if __name__ == "__main__":
    main()