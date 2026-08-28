import math
import  math as m
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))
c = float(input("Nhập c: "))
print(f"Phương trình bậc 2 có: {a}x^2 + {b}x + {c}")
if a != 0:
    delta = m.pow(b,2) - 4*a*c
    if delta < 0:
        print("Phương trình vô nghiệm")
    elif delta == 0:
        x1 = x2 = -b / (2 * a)
        print(f"Phương trình có nghiệm kép: {x1}")
    else:
        x1 = (-b + m.sqrt(delta)) / (2 * a)
        x2 = (-b - m.sqrt(delta)) / (2 * a)
        print(f"x1 = {x1}, x2 = {x2}")
else:
    print("Không có phương trình bậc 2")