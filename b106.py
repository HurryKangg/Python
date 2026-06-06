#Viết chương trình để tách các từ một chuỗi thành danh sách
def doc_file(file_name):
    #Hàm này đọc nội dung từ file văn bản
    with open(file_name, 'r', encoding='utf-8') as file:
        noidung = file.read()
    return noidung
def tach_tu(file_name):
    #Hàm này để tách các từ trong  một chuỗi thành danh sách
    noidung = doc_file(file_name)
    danhsachtu = noidung.split()
    return danhsachtu
file_name = 'vanban.txt'
danhsachtu = tach_tu(file_name)
print("Danh sách các từ trong chuỗi là:", danhsachtu)

#Cách 2: sử dụng thư viện re để xử lý phức tạp hơn

import re
def doc_file(file_name):
    #Hàm này để đọc nội dung từ một file văn bản
    with open(file_name, 'r' , encoding='utf-8') as file:
        noi_dung = file.read()
    return noi_dung
def tach_tu(file_name):
    #Hàm này để tách các từ trong một chuỗi thành danh sách
    noi_dung = doc_file(file_name)
    #Sử dụng regular expression để tách từ
    danh_sach_tu = re.findall(r'\b\w+\b', noi_dung)
    return danh_sach_tu
file_name = 'vanban.txt'
danh_sach_tu = tach_tu(file_name)
print("Danh sách các từ trong chuỗi là:", danh_sach_tu)