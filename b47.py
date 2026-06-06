#Viết chương trình để lấy tất cả các giá trị trong dictonary
#Khởi tạo một dictionary với các giá trị
my_dict = {'name': 'Khang',
           'age': 18,
           'city': 'Thành phố Hồ Chí Minh'}
#In ra dictionary đã tạo
print("Dictionary ban đầu:", my_dict)
#Lấy tất cả các giá trị trong dictionary
value_dict = my_dict.values()
#In ra các giá trị trong dictionary
value_list_dict = list(value_dict)
print("Các giá trị trong dictionary:", value_list_dict)