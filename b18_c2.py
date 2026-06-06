#Viết hàm để chuyển độ C sang độ K
def nhiet_do(do_C):
    return do_C + 273
try:
    nhap_so = float(input("Nhập độ C: "))
    do_K = nhiet_do(nhap_so)
    print(f"Nhiệt độ {nhap_so} C là: {do_K}")
except ValueError:
    print("Vui lòng nhập lại")