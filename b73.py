#Viết chương trình để đếm số dòng trong một file văn bản
#open() để mở file
#Đếm dòng dùng count()
file_path = 'example.txt'
try:
    with open(file_path,'r') as file:
        #đếm số lượng dòng trong file
        noi_dung_dem = sum(1 for line in file )
        print(f"Số lượng dòng trong file: {noi_dung_dem}")
except FileNotFoundError:
    print(f"không tìm thấy file: {file_path}")
except Exception as e:
    print(f"Đã xảy ra lỗi {e}")