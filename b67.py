#Viết chương trình để kiểm tra một chuỗi có chứa một từ không
my_str = "Học Viện Hàng Không Việt Nam VAA"
word = input("Nhập từ khóa vào đây: ")
tukhoa = word in my_str
print(tukhoa)
#Viết chương trình sử dụng phương thức find()
timtukhoa = my_str.find(word) != -1
print(timtukhoa)