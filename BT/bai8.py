def namnhuan(nam):
    if nam %4 == 0 and nam %100 != 0 or nam %400 == 0:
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