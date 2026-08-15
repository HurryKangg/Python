#Viết chương trình để xóa tất cả các phần tử trong set
#Khởi tạo set ban đầu
my_set = {1 , 2 , 3 , 4 , 5 , 6}
my_set1 = {1 , 2 , 3 , 4 , 5 , 6}
print("Set ban đầu: ", my_set)
my_set.clear()
print("Set đã xóa tất cả:", my_set)
for i in list(my_set1):
    my_set1.remove(i)
    print("Xóa tất cả set với remove(): ", my_set1)