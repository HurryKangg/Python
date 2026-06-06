#Viết chương trình để đếm số câu trong một đoạn văn
import re 

def dem_so_cau_1(doan_van):
    """Hàm này sử udnjg regex để tách ddaonj văn thành các câu và đếm số câu"""
    #Sử  dụng regex để tách đoạn văn thành các câu
    cau = re.split(r'[.?!]', doan_van)
    #loại bỏ các phàn tử rỗng
    cau = [c for c in cau if c.strip()]
    return len(cau)
#Nhập đoạn văn từ người dùng
doan_van = input("Nhập một đoạn văn:")
#Gọi hàm và in kết quả 
socau = dem_so_cau_1(doan_van)
print("Số câu trong đoạn văn là:", socau)

#Cách 2: Duyệt qua từng ký tự và đếm số dấu chấm câu
def dem_so_cau_2(doan_van):
    """Hàm này duyệt  qua từng ký tự trong đoạn văn vầ đếm số dấu trong câu để xác định số câu"""
    so_cau = 0
    dau_cau={'.','?','!'}
    for ky_tu in doan_van:
        if ky_tu in dau_cau:
            so_cau += 1
    return so_cau
#Nhập đoạn văn từ người dùng
doan_van = input("Nhập một đoạn văn:")
#Gọi hàm và in kết quả
socau = dem_so_cau_2(doan_van)
print("Số câu trong đoạn văn là:", socau)