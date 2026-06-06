#Viết chương trình để kiểm tra mộ tphaafn tử có tồn tajhi trong tuple không
#Khởi tạo một tuple với các giá trị
tuple = (1,2,3,4,5)
#in tupolle đã tạo
print("Tuple đã tạo:", tuple)
#Nhập phần tử cần kiểm tra từ người dùng
element = input("Nhập phần tử cần kiểm tra: ")
#Kiểm tra phần tử có tồn tại trong tuple không
try:
    #cố  gắng chuyển đổi phần tử nhập vào thành số nguyên
    element = int(element)
except ValueError:
    try:
        #Nếu không phải số nguyên, cố gắng chuyển đổi thành số thực
        element = float(element)
    except ValueError:
        #Nếu không phải số thực, giữ nguyên dưới dạng chuỗi
        pass
if element in tuple:
    print(f"Phần tử {element} tồn tại trong tuple.")
else:
    print(f"Phần tử {element} không tồn tại trong tuple.")