#Viết hàm để tính chu vi và diện tích hình tròn
#Chu vi = 2 pi * R
#Diện tích = pi * R^2
#với pi ~ 3,24159
import math
#Hàm tính chu vi hình chữ nhật
def chu_vi(ban_kính_hinh_tron):
    return 2 * math.pi * ban_kính_hinh_tron
def dien_tich(ban_kinh_hinh_tron):
    return math.pi * ban_kinh_hinh_tron * ban_kinh_hinh_tron
try:
    nhap_so_ban_kinh = float(input("Nhập bán kính: "))
    if nhap_so_ban_kinh < 0:
        print("Bán kính phải là một số không âm")
    else:
        ket_qua_chu_vi = chu_vi(nhap_so_ban_kinh)
        ket_qua_dien_tich = dien_tich(nhap_so_ban_kinh)
        print(f"Bán kính hình tròn là {nhap_so_ban_kinh}")
        print(f"Chu vi hình tròn là: {ket_qua_chu_vi}")
        print(f"Diện tích hình tròn là: {ket_qua_dien_tich}")
except ValueError:
    print("Vui lòng nhập số lại")