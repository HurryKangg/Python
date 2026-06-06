#Viết chương trình để xóa khỏi một cặp key-value khỏi dictionary
#Khởi tạo một dictionary với các giá trị
#pop() để xóa một cặp key-value khỏi dictionary
my_dict = {'name': 'Khang', 'age': 18, 'city': 'Thành phố Hồ Chí Minh'}
#In ra dictionary đã tạo
print("Dictionary ban đầu:", my_dict)
#Nhập khóa cần xóa từ người dùng
del_key = input("Nhập khóa cần xóa: ")
if del_key in my_dict:
    my_dict.pop(del_key)
    print(f"Đã xóa khóa '{del_key}' khỏi dictionary.")
else:
    print(f"Khóa '{del_key}' không tồn tại trong dictionary.")
#In ra dictionary sau khi xóa
print("Dictionary sau khi xóa cặp key-value:", my_dict)