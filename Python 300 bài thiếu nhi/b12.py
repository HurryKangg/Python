def tinhtong(n):
    if n < 1:
        return "nhập số n với số nhỏ hơn 1"
    return (n*(n+1))/2
try:
    nhapso = int(input("Nhập số n: "))
    if nhapso < 1:
        print("Vui lòng nhập lại số nhỏ hơn 1")
    else:
        ketqua = tinhtong(nhapso)
        print(f"Kết quả tổng số là {ketqua}")
except ValueError:
    print("Vui lòng nhập số")
