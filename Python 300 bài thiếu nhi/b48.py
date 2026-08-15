#Viết chương trình để lất tất cả các cặp key-value trong dictionary
#Khởi tạo một dictionary với các giá trị
my_dict = {'name': 'Khang', 'age': 18, 'city': 'Thành phố Hồ Chí Minh'}
#In ra dictionary đã tạo
print("Dictionary ban đầu:", my_dict)
#Lấy tất cả các cặp key-value trong dictionary
items_dict = my_dict.items()
#In ra các cặp key-value trong dictionary
list_items_dict = list(items_dict)
print("Các cặp key-value trong dictionary:", list_items_dict)