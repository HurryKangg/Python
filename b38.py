#Viết chương trình để đếm số lần xuất hiện của một phần tử trong tuple
#Khởi tạo một tuple với các giá trị
tuple = (1, 2, 3, 4, 5, 2, 3, 2)
#In tuple đã tạo
print("Tuple đã tạo:", tuple)
#Nhập phần tử cần đến từ người dùng
element = int(input("Nhập phần tử cần đếm: "))
try:
    element = int(element)
except ValueError:
    try:
        element = float(element)
    except ValueError:
        pass
if element in tuple:
    count = tuple.count(element)
    print(f"Phần tử {element} xuất hiện {count} lần trong tuple.")
else:
    print(f"Phần tử {element} không tồn tại trong tuple.")
    
#Đếm số lần xuất hiện của phần tử trong tuple
