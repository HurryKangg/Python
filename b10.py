def giatri(a,b):
    while b != 0:
        a, b=b , a%b
    return a
try:
    soA = int(input("Nhập trá trị a: "))
    soB = int(input("Nhập giá trị b: "))
    uscln = giatri(soA, soB)
    print("Ước số chung lớn nhất trong 2 số: ", uscln)
except ValueError:
    print("Vui long nhap lai")