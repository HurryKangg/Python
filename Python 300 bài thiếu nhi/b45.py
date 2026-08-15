#Viết chương trình để kiểm tra một key có tồn tại trong dictionary hay không
#Khởi tạo một dictionary với các giá trị
my_dict = {'name': 'Khang', 'age': 18, 'city': 'Thành phố Hồ Chí Minh'}
#In ra dictionary đã tạo
print("Dictionary ban đầu:", my_dict)
#Nhập khóa cần kiểm tra từ người dùng
check_key = input("Nhập khóa cần kiểm tra: ")
if check_key in my_dict:
    check_keyword = my_dict[check_key]
    print(f"Khóa '{check_key}' tồn tại trong dictionary với giá trị: {check_keyword}")
else:
    print(f"Khóa '{check_key}' không tồn tại trong dictionary.")
    