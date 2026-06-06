#Viết chương trình để bắt lỗi khi truy cập chỉ mục không tồn tại
#Chương trình báo lỗi dùng IndexError
try:
    my_list = [1,2,3,4]
    value = my_list[0]
except IndexError:
    value = "Error! Index out of range"

print(value)