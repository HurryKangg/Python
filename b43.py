#Viết chương trình để thêm một cặp key-value vào một dictionary
#Khởi tạo một dictionary với các giá trị
my_dict = {'name': 'Khang', 'age': 18, 'city': 'Thành phố Hồ Chí Minh'}
#In ra dictionary đã tạo
print("Dictionary ban đầu:", my_dict)
#Nhập khóa cần thêm từ người dùng
new_key = input("Nhập khóa mới: ")
#Nhập giá trị tương ứng với khóa mới
new_value = input("Nhập giá trị cho khóa mới: ")
#Thêm cặp key-value vào dictionary
my_dict[new_key] = new_value
#In ra dictionary sau khi thêm
print("Dictionary sau khi thêm cặp key-value:", my_dict)