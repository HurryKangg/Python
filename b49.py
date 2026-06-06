#Viết chương trình để đếm số lượng key-value trog dictionnary
#Khởi tạo dictionary ban đầu với các giá trị
my_dict = {'name':'Khang',
           'age': 18,
           'city': 'Thành phố Hồ Chí Minh'}
#In ra dictionary đã tạo
print("Dictionary ban đầu:", my_dict)
#Đếm số lượng ket-value
count1 = len(my_dict)
print("Số lượng key-value trong dictionary: ", count1)
count2 = len(my_dict.items())
print("Số lượng key-value trong dictionary (dùng items): ", count2)
count3 = 0
for key in my_dict:
    count3 += 1
print("Số lượng key-value trong dictionary (dùng vòng lặp): ", count3)