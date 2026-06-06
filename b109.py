#Viết chương trình để loại bỏ các ký tự đặc biệt khỏi chuỗi
import re
def loai_bo_ky_tu_dac_biet(chuoi):
    #Hàm này để loại bỏ các ký tự đặc biệt khỏi chuỗi
    chuoi_sach = re.sub(r'[^A-Za-z0-9]', ' ', chuoi)
    return chuoi_sach
chuoi_ban_dau = "Hello, World! Đây là một chuỗi #123 với ký tự đặc biệt Python @2024."
print("Chuỗi ban đầu là:", chuoi_ban_dau)
chuoi_sach = loai_bo_ky_tu_dac_biet(chuoi_ban_dau)
print("Chuỗi sau khi loại bỏ ký tự đặc biệt là:", chuoi_sach)