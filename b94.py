#Viết chương trình để bắt lỗi khi chuyển đổi kiểu dữ liệu không hợp lệ
#Báo lỗi với ValueError
try:
    value = int('hello')
except ValueError:
    value = "Error: Invalid type conversion"
    print(value)