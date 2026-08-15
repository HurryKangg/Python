#Viết chương trình để đọc file theo từng dòng
#readline() hoặc vòng lặp for để đọc từng dòng
file_path = 'example.txt'
try:
    with open(file_path, 'r') as file:
        for line in file:
            print(line, end='')
except FileNotFoundError:
    print(f"Không tìm thấy file: {file_path}")
except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")