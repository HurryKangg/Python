#Viết chương trình để bắt lỗi khi truy cập key không tồn tại trong dictionary
#Dùng keyError
try:
    my_dict = {'name': 'Khang', 'age': 18}
    value = my_dict['name']
except KeyError:
    value = "Error: key not found in dictionary"
    print(value)