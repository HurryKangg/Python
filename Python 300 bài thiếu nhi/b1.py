def so_nguyen(n):
    if n > 0:
        return "la so duong"
    elif n<0:
        return "la so am"
    else:
        return "nhap lai so duong va am"
try:
    nhapso = int(input("Nhap so n: "))
    songuyen = so_nguyen(nhapso)
    print(f"so {nhapso} {songuyen}")
except ValueError:
    print("Vui long nhap lai")