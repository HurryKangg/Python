#Viết chương trình để chuyển đổi chuỗi thành chữ thường
upper_str = "HUỲNH VÕ ANH KHANG"
print("Chuỗi ban đầu: ",upper_str)
lower_str = upper_str.lower()
print("Chuỗi được in thành chữ thường là: ", lower_str)

#Sử dụng hàm for và hàm ord() để chuyển đổi từng ký tự trong chuỗi thành chữ thường
str0 = "Huỳnh Võ Anh Khang"
#Chuyển đổi thành chữ thường
lowercase_str = ""
for lower in str0:
    if 'A' <= lower <= 'Z':
        lowercase_str += chr(ord(lower)+32)
    else:
        lowercase_str += lower
print(lowercase_str)