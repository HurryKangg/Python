#Viết Chương tình để tạo một chuỗi
#Khởi tạo một chuỗi
str0 = "Hello, World"
print(str0)
#Khởi tạo thêm các chuỗi đơn và kép
str1 = "Hello, World"
str2 = 'Hello, my friend'
print(str1)
print(str2)
#Khởi tạo chuỗi ba dấu ngoặc kép hoặc ngoặc đơn
str3 = """Hello, my girlfrienđ"""
str4 = '''Hello, my boyfriend'''
print(str3)
print(str4)
#Khởi tạo chuỗi hàm str():Hàm này chuyển đổi một đối tượng thành chuỗi
num = 123
str5 = str(num) # '123'
print(str5)
#Khởi tạo nối chuỗi 2 chữ
str6 = "Hello, " + "World"
print(str6)
#Khởi tạo tên name để + thêm vào str đã có sẵn
name = "World"
str7 = f"Hello, {name}"
print(str7)
#Khởi tạo một chuỗi dùng format():Đây là một cách để tạo chuỗi có chứa các biến
name1 = "World"
str8 = "Hello, {}!".format(name1)
print((str8))