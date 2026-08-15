#Viết chương trình để nối hai chuỗi
str1 = "Khi ông "
str2 = "mặt trời"
str3 = str1 + str2
print("Chuỗi đã tạo: ", str3)
#Khởi tạo chuỗi với join()
#tạo hai chuỗi
str1 = "Huỳnh Võ "
str2 = "Anh Khang"
str4 = "".join([str1, str2])
print(str4)
#Khởi tạo chuỗi với f-string để nối hai chuỗi
str1 = "Hurry"
str2 = "Kangg"
#Nối hai chuõi
str5 = f"{str1}{str2}"
print(str5)
#Khởi tạo chuỗi sử dụng format
str1 = "Tôi"
str2 = 'Tôi yêu {}'.format(str1)
print(str2)