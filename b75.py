#Viết chương trình để đếm số ký tự trong một file văn bản
#Đường dẫn đến file văn bản
file_path = 'example.txt'
try:
    with open(file_path,'r') as file:
        noi_dung = file.read() 
        hieu_ung_noi_dung = ''.join(c for c in noi_dung if c not in (' ','\n','\t'))
        char_dem = len(hieu_ung_noi_dung)
        print(f'Số lượng ký tự trong file(bỏ qua khoảng trắng và xuống dòng): {char_dem}')
except FileNotFoundError:
    print(f"Không tìm thấy file: {file_path}")
except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")