def hamsoluythua(coso, somu):
    ketqua = 1
    for _ in range(abs(somu)):
        ketqua *= coso
    if somu < 0:
        ketqua = 1 / ketqua
    return ketqua
try:
    coso = float(input("Nhập cơ số: "))
    somu = int(input("Nhập số mũ: "))
    hamsomu = hamsoluythua(coso,somu)
    print(f"{coso} ^ {somu} = {hamsomu}")
except ValueError:
    print("Vui lòng nhập số")