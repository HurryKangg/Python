"""Nhập 3 điểm trên hệ trục tọa độ Oxy
1. Xác định 3 điểm có tạo thành tam giác không
2. Nếu tạo thành tam giác:
    2.a Xuất ra chu vi của tam giác
    2.b Xuất ra diện tích của tam giác
"""
import math as m
#Nhập dữ liệu
xA = float(input("Nhập xA: "))
yA = float(input("Nhập yA: "))
xB = float(input("Nhập xB: "))
yB = float(input("Nhập yB: "))
xC = float(input("Nhập xC: "))
yC = float(input("Nhập yC: "))

ab = m.sqrt((xB - xA)**2 + (yB - yA)**2)
bc = m.sqrt((xC - xB)**2 + (yC - yB)**2)
ac = m.sqrt((xC - xA)**2 + (yC - yA)**2)

#Kiểm tra
if (ab + bc > ac) and (ab + ac > bc) and (ac + bc > ab):
    #Chu vi tam giác
    cv = ab + bc + ac
    print(f"Chu vi tam giác: {round(cv, 2)}")
    #Diện tích tam giác
    p = cv / 2
    s = m.sqrt(p*(p - ab)*(p-bc)*(p - ac))
    print(f"Diện tích tam giác: {round(s, 2)}")
else:
    print("Không tạo thành tam giác")
