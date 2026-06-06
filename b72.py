#Viết chương trình để ghi nội dung vào một file văn bản
#open() để mở file
#Write để  ghi nội dung vào file
file_path = 'example.txt'
noi_dung_de_viet = ' my name is khang and how are you today'
try:
    with  open(file_path, 'w') as file:
        file.write(noi_dung_de_viet)
        print(f"Nội dung được ghi là: {file_path}")
except FileNotFoundError:
    print(f"File này không thể thấy: {file_path}")
except Exception as e: 
    print(f"Vui lòng nhập lại file: {e}")