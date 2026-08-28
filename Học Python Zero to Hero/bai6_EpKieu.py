#ép kểu
import datetime

a = 5
b = 2
c = a/b
print(type(a))
print(type(b))
print(type(c))

n = 100
m = "200"
print(str(n) + m)
print(n + int(m))


str1 = "Khang"
str2 = "Anh Khang"
print(str1 + str2)
print(str1 in str2)
print(str1.lower()) #viết thường
print(str1.upper()) #viết HOA
print(str1.title()) #tiêu đề chuỗi
print(str2.strip())
print(str2.replace("Khang", "Kang"))
print(str1.split("."))
print(str1.split(str2)) #tách chuỗi để phân cách
print(str1.startswith("Kh")) #kiểm tra chuỗi bắt đầu
print(str1.endswith("ng")) #kiểm tra chuỗi kết thúc

namsinh = input("Nhập năm sinh: ")

#ép kiểu int vì namsinh đang ở dạng str chuỗi
namSinhDangSo = int(namsinh)

tuoi_hien_tai = 2026 - namSinhDangSo
print(f"Năm nay bạn: {tuoi_hien_tai} tuổi")