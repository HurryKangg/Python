#Viết chương trình để sao chép nội dung của một file sang file khác
#mở file nguồn Dùng open() với ('r')
#mở file đích dùng open() với ('w')
file_nguon_dung = 'source.txt'
file_dich_dung  = 'destination.txt'
try:
    with open(file_nguon_dung, 'r') as file_nguon:
        noi_dung = file_nguon.read()
    with open(file_dich_dung, 'w') as file_dich:
        file_dich.write(noi_dung)
    print(f"Nội dung đã được sao chép từ '{file_nguon_dung}' sang '{file_dich_dung}'")
except FileNotFoundError:
    print(f"Không tìm thấy file: {file_nguon_dung} và {file_dich_dung}")
except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")