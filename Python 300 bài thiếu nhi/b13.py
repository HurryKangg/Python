import math as m
def songuyento(n):
    if n <= 1: #1
        return False
    if n <= 3: #2
        return True
    if n %2 == 0 or n %3 == 0: #3
        return False
    i = 5
    while i <= m.sqrt(n):
        if n %i == 0 or n %(i+2) == 0 :
            return False
        i += 6
    return True
try:
    nhapso = int(input("Nhập số n: "))
    if songuyento(nhapso):
        print(f"{nhapso} là số nguyên tố")
    else:
        print(f"{nhapso} là không phải số nguyên tố")
except ValueError:
    print("Vui lòng nhập lại số")