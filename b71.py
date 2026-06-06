#Viết chương trình để đọc nội dung của một file văn bản
# hàm open() để mở file
#ham read() để đọc nội dung file
file_path =  'example.txt'
try:
    #mở file văn bản với chế độ đọc
    with open(file_path, 'r') as file:
        #Đọc toàn bộ nội dung của file
        noi_dung = file.read()
        #In nội dung của file
        print("Nội dung của file: ")
        print(noi_dung)
except FileNotFoundError:
    print(f"Không tìm thấy file: {file_path}")
except Exception as e:
    print(f"Vui lòng nhập lại: {e}")