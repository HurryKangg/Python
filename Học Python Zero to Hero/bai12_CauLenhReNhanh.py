x = input("Nhập số nguyên: ")
x = int(x)
#ví dụ 1
if x>0:
    print(f"{x} là số dương")
else:
    print(f"{x} là số âm")
#ví dụ 2
if x %2 == 0:
    print(f"{x} là số chẵn")
else:
    print(f"{x} là số lẻ")
#ví dụ 3
if x >= 9:
    print("Xếp loại: Xuất sắc")
elif x >8:
    print("Xếp loại: Giỏi")
elif x >= 7:
    print("Xếp loại: Khá")
elif x >= 5:
    print("Xếp loại: Trung bình")
else:
    print("Xếp loại: Yếu")