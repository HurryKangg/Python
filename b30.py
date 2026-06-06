#Viết chương trình để đếm số lần xuất hiện của một phần tử trong danh sách
#count() đối tượng trong danh sách list()
#Khởi tạo danh sách
danh_sach = [1,2,4,5,5,2,6,8,9,3,10]
#in danh sách ban đầu
print("Danh sách ban đầu: ", danh_sach)
#Nhập phần tử muốn đếm số lần xuất hiện từ người dùng 
nhap_so_phan_tu = input("Nhập số phần tử muốn đếm số lần xuất hiện: ")
try:
    nhap_so_phan_tu = int(nhap_so_phan_tu)
except ValueError:
    try:
        nhap_so_phan_tu = float(nhap_so_phan_tu)
    except ValueError:
        pass
#Đếm số lần xuất hiện phần tử trong danh sách'
so_dem = danh_sach.count(nhap_so_phan_tu)
print(f"Phần tử {nhap_so_phan_tu} danh sách sau khi só lần xuất hiện là: ",so_dem)