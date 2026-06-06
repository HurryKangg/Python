#Viết chương trình để truy cập giá trị của một key trong dictionary
#Khởi tạo một dictionary với các giá trị
my_dict = {'name': 'Khang', 'age': 18, 'city': 'Thành phố Hồ Chí Minh'}
#Truy cập giá trị của key 'name'
print("Dictionary đã tạo:", my_dict)
key = input("Nhập khóa cần truy cập: ")
#kiểm tra xem khóa có tồn tại trong dictionary không
if key in my_dict:
    value = my_dict[key]
    print(f"Giá trị của khóa '{key}' là: {value}")
#In ra phần tử đã truy cập
else:
    print(f"Khóa '{key}' không tồn tại trong dictionary.")
