#Viết chương trình để đếm số lần xuất hiện của một ký tự
str0 = "Đại Học Công Thương TPHCM HUIT"
print('Chuỗi ban đầu đã tạo: ', str0)
#Nhập vào ký tự
char_count = input("Ký tự cần đếm: ")
count_str =  str0.count(char_count)
print(f"Số lần xuất hiện của ký tự {char_count} là: {count_str}")