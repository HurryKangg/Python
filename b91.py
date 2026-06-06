#Viết chương trình để bắt lỗi chia ch 0
try:
    result = 10 / 0
except ZeroDivisionError:
    result = "Error: Division by zero is not allowed!"
    print(result)