file_path = 'example.txt'
try:
    with open(file_path,'r') as file:
        noi_dung_line = file.readlines()
        dem_line = len(noi_dung_line)
        print(f"Nội dung được đếm là: {dem_line}")
except FileNotFoundError:
    print(f"Không tìm thấy file: {file_path}")
except Exception as e:
    print(f"Vui lòng load file: {e}")