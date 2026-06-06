def tim_so(n):
    if n %2 == 0:
        return "Là số chẵn"
    else:
        return "Là số lẻ"
try:
    nhap_so = int(input("Nhập số n: "))
    ketqua = tim_so(nhap_so)
    print(f"số {nhap_so} {ketqua}")
except ValueError:
    print("Vui lòng nhập lại số")