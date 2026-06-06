#Viết chương trình để bắt lỗi khi đọc file không tồn tại
#Chương trình báo lỗi với FileNotFoundError
def doc_file(file_path):
    try:
        with open(file_path, 'r') as file:
            noidung = file.read()
    except FileNotFoundError:
        noidung = "Error: File note found!"