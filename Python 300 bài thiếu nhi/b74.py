#Viết chương trình để đếm số từ trong một file văn bản
#open() để mở tài liệu
#Đường dẫn đến file văn bản
file_path = 'example.txt'
try:
    with open(file_path,'r') as file:
        dem_tu = 0
        for line in file:
            tu = line.split()
            dem_tu += len(tu)
        print(f"Số lượng từ trong file: {dem_tu}")
except FileNotFoundError:
    print(f'Không thấy file: {file_path}')
except Exception as e:
    print(f'Vui lòng nhập lại file: {file_path}')