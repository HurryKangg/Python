#Viết chương trình để thêm một phần tử vào đầu danh sách
#insert() để chèn phần tử vào đầu
danh_sach = [1,2,3,4,5,6]
nhap_so = input("Nhập số trong danh sách: ")
danh_sach.insert(0, nhap_so)
print("Danh sách đã xuất ra số đầu danh sách là: ", danh_sach)