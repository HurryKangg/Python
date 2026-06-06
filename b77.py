#Viết chương trình để xóa file văn bản
#os.remove để xóa file
import os
file_path = 'example.txt'
#dùng os để remove file
try:
    if os.path.isfile(file_path):
        os.remove(file_path)
        print(f"File '{file_path}' đã được xóa")
    else:
        print(f"File '{file_path}' chưa xóa")
except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")      