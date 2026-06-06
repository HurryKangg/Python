#Viết chương trình để chuyển đổi một danh sách thành set
list1 = [1,2,3,4,5,6]
print("Danh sách ban đầu trước khi set: ", list1)
my_set = set(list1)
print("Danh sách được set: ", my_set)
#sử dụng vòng lặp fo để thêm từng phần tử của danh sách vào set
#Khởi tạo set rỗng
my_set = set()
#Duyệt qua từng phần tử của danh sách và thêm vào set
for item in list1:
    my_set.add(item)
    print("Set được sử dụng vòng lặp for: ", my_set)
