#Viết chương trình để đếm số ký tự trong chuỗi
def dem_so_ky_tu_1(chuoi):
    """Hàm này nhận vào một chuỗi và trả về số ký tự trong chuỗi đó."""
    #Đếm số ký tự trong chuỗi
    return len(chuoi)
#Nhập chuỗi từ người dùng
chuoi  = input("Nhập một chuỗi: ")
sokytu = dem_so_ky_tu_1(chuoi)
print("Số ký tự trong chuỗi là:", sokytu)


#Cách 2: Duyệt qua từng ký tự và đếm
def dam_so_ky_tu_2(chuoi):
    """Hàm này nhận vào một chuỗi và trả về số ký tự trong chuỗi đó."""
    dem = 0
    for ky_tu in chuoi:
        dem += 1
    return dem
#Nhập chuỗi từ người dùng
chuoi  = input("Nhập một chuỗi: ")
sokytu = dam_so_ky_tu_2(chuoi)
print("Số ký tự trong chuỗi là:", sokytu)