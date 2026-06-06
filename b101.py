#Viết chương trình để đếm số ký tự trong chuỗi 
def dem_so_tu(chuoi):
    """Hàm này nhận vào một chuỗi và trả về số tử trong chuỗi đó."""
    #Tách chuỗi thành danh sách các từ
    danh_sach_tu = chuoi.split()
    #Đếm số tử trong danh sách
    so_tu = len(danh_sach_tu)
    return so_tu
#Nhập chuỗi từ người dùng
chuoi = input("Nhập một chuỗi:")
sotu = dem_so_tu(chuoi)
print("Số từ trong chuỗi là:", sotu)