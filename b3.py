#Tìm số lớn nhất trong 3 số a,b,c,d
def max_so(a,b,c,d):
    if a >= b and a >= c and a >= d:
        return "a lớn nhất"
    elif b >= a and b >= c and b >= d:
        return "b lớn nhất"
    elif c >= a and c >= b and c >= d:
        return "c lớn nhất"
    else:
        return "d lớn nhất"
try:
    nhapA = int(input("Nhập số A: "))
    nhapB = int(input("Nhập số B: "))
    nhapC = int(input("Nhập số C: "))
    nhapD = int(input("Nhập số D: "))
    ketqua = max_so(nhapA,nhapB,nhapC,nhapD)
    print("Số lớn nhất trong 4 số là ", ketqua)
except ValueError:
    print("Vui lòng nhập lại số")