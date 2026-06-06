#Viết chương trình để xóa một phần tử trong danh sách
#remove() xóa 1 phần tử trong danh sách
danh_sach = [1,2,3,4,5]
#Nhập số phần tử muốn xóa từ người dùng
nhap_so_xoa = input("Nhập 1 phần sẽ xóa: ")
#Chuyển đổi phần tử nhập vào từ người dùng thành kiểu dữ liệu tương ứng
try:
    #Cố gắng chuyển đổi phần từ nhập vào thành số nguyên
    nhap_so_xoa = int(nhap_so_xoa)
except ValueError:
    try:
        #Nếu không phải số nguyên, cố gắng chuyển đổi thành số thực
        nhap_so_xoa = float(nhap_so_xoa)
    except ValueError:
        #Nếu không phải số thực, giữ nguyên dưới dạng chuỗi
        pass
#Xóa phần tử khổi danh sách
if nhap_so_xoa in danh_sach:  
    danh_sach.remove(nhap_so_xoa)
    print("Danh sách có số phần tử bị xóa là: ", danh_sach)
else:
    print("Vui lòng nhập lại số chính xác, phần tử không tồn tại")