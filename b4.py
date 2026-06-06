def giatienxedi(km):
    if km <= 1:
        tongtien = 10000
    elif km <= 10:
        tongtien = 10000 + (km-1)*8500
    else:
        tongtien = 10000 + 9*8500 + (km-10)*7500
    return tongtien
try:
    nhapgiatien = float(input("Nhap so km di: "))
    if nhapgiatien < 0:
        print("Vui long nhap lai so km di")
    else:
       ketqua = giatienxedi(nhapgiatien)
    print(f"Tong so tien km da di la {ketqua}")
except ValueError:
    print("Vui long nhap lai")
