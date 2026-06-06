#Viết chương trình để ghi thêm nội dùng vào cuối
#append() 'a' để thêm vào file
#write() dùng để viết file
file_path = 'example.txt'
noi_dung_add = "\n Toi Ten La Khang Va Toi Da Co Ny"
try:
    with open(file_path, 'a') as  file:
        file.write(noi_dung_add)
    print(f"Nội dung được ghi thêm vào file '{file_path}'")
except FileNotFoundError:
    print(f"Không tìm thấy file: {file_path}")
except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")