#Viết hàm để chuyển độ C sang độ F
def nhiet_do(do_C):
    return do_C * 9/5 + 32
try:
    nhap_so = float(input("Nhập độ C: "))
    do_F = nhiet_do(nhap_so)
    print(f"Nhiệt độ {nhap_so} C là: {do_F}")
except ValueError:
    print("Vui lòng nhập lại")