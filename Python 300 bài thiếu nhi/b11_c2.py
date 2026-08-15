def giaithua(n):
    if n<0:
        return "Giai thừa không xác định cho số âm"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * giaithua(n-1)
try:
    so = int(input("Nhập số n: "))
    if so<0:
        print("Vui lòng nhập lại số giai thừa")
    else:
        ketqua = giaithua(so)
        print(f"Giai thừa của {so} là {ketqua}")
except ValueError:
    print("Vui lòng nhập lại số")    