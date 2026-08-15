#Viết chương trình để kiểm tra một phần tử có tòn tại trong set
#Dùng in đẻ kiểm tra có trong phần tử không
my_set = {'White','Black','Red'}
#In ra set ban đầu
print("Set ban đầu:", my_set)
set_key = (input("Nhập phần tử cần kiểm tra: "))
#Kiểm tra phần tử 'Red' có trong set không
if set_key in my_set:
    print("có trong set")
else:
    print("không có trong set")
