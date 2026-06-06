#Viết chương trình để nối hai dictionary
#Khởi tạo hai dictionary với các giá trị
#In ra dictionary thứ nhất
my_dict1 = {'name': 'Khang', 'age': 18}
#In ra dictionary thứ hai
my_dict2 = {'city': 'Thành phố Hồ Chí Minh'}
print("Dictionary thứ nhất:", my_dict1)
print("Dictionary thứ hai:", my_dict2)
#Phương pháp 1: sử dụng phương thức update()
my_dict3 = my_dict1.copy()  # Tạo bản sao của dictionary thứ nhất
my_dict3.update(my_dict2)  # Cập nhật bản sao với các cặp key-value từ dictionary thứ hai
print("Dictionary sau khi nối (phương pháp 1):", my_dict3)
#Phương pháp 2: sử dụng toán tử ** để nối hai dictionary
my_dict4 = {**my_dict1, **my_dict2}  # Nối hai dictionary bằng toán tử **
print("Dictionary sau khi nối (phương pháp 2):", my_dict4)