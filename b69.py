#Viết chương trình để tách chuỗi thành danh sách các từ
#Dùng split() để tách chuỗi
#chuỗi an đâu 
my_str = "Huỳnh Võ Anh Khang sẽ quyết tâm đỗ NV1"
print("Chuỗi ban đầu: ", my_str)
#Tách chuõi
spilt_str = my_str.split()
print("Danh sách các từ (tách bằng khoảng trắng)", spilt_str)
#Tách chuỗi bằng dấu phẩy
str_comma = "apple, banana, lemon, pear, orange, durian"
print("Chuỗi ban đầu: ", str_comma)
word_str_comma = str_comma.split(',')
print("Chuỗi được tách bằng dấu phẩy: ", word_str_comma)
#Tách chuỗi bằng dấu chấm
str_comma1 = 'this.is.my.iphone' 
word_str_comma1 = str_comma1.split('.')
print("Chuỗi được tách bằng dấu chấm: ", word_str_comma1)