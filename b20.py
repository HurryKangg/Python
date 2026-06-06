#Viết hàm để tính chu vi và diện tích hình chữ nhật
#Chu vi (P) = 2*(dài + rộng)
#Diện tích (S) = dài * rộng
import math
def chu_vi_hinh_chu_nhat(a,b):
    return (a + b)*2
def dien_tich_hinh_chu_nhat(a,b):
    return a * b
try:
    dai = float(input("Nhập Chiều Dài: "))
    rong = float(input("Nhập Chiều Rộng: "))
    if dai < 0 and rong < 0:
        print("Chiều dài và Chiều rộng không âm")
    else:
        ket_qua_chu_vi = chu_vi_hinh_chu_nhat(dai,rong)
        ket_qua_dien_tich = dien_tich_hinh_chu_nhat(dai,rong)
        print(f"Chiều dài là {dai}")
        print(f"Chiều rộng là {rong}")
        print(f"Chu vi hình chữ nhật là: {ket_qua_chu_vi}")
        print(f"Diện tích hình chữ nhật là: {ket_qua_dien_tich}")
except ValueError:
    print("Vui lòng nhập lại số")