#Viết Chương trình danh sách tìm số lớn nhất
def tim_max(so):
    if not so:
        return "Danh sách rỗng, không có số lớn nhất"
    so_lon_nhat = so[0]
    for So in so:
        if So > so_lon_nhat:
            so_lon_nhat = So
    return so_lon_nhat
try:
    nhap_so = input("Nhập các số, cách nhau bởi dấu cách: ")
    so = [float(So) for So in nhap_so.split()]
    if not so:
        print("Danh sách rỗng, không có số lớn nhất")
    else:
        so_lon_nhat = tim_max(so)
        print(f"Số lớn nhất trong danh sách là: {so_lon_nhat}")
except ValueError:
    print("Vui lòng nhập lại số")