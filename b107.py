#Viết chương trình để nối các từ trong danh sách thành một chuõi
def noi_tu_thanh_chuoi(danh_sach_tu):
    #Hàm này để nối các từ trong danh sách thành một chuỗi
    chuoi_ket_qua = ' '.join(danh_sach_tu)
    return chuoi_ket_qua
danh_sach_tu = ["Học", "Python", "Thật", "Dễ"]
#Gọi hàm và in kết quả
chuoi_ket_qua = noi_tu_thanh_chuoi(danh_sach_tu)
print("Chuỗi kết quả là:", chuoi_ket_qua)

#Cách 2: Sử dụng vòng lặp để nối các từ trong danh sách thành một chuỗi
def noi_tu_thanh_chuoi(danh_sach_tu):
    #hàm để nối các từ trong danh sách thành một chuỗi
    chuoi_ket_qua = ""
    for tu in danh_sach_tu:
        chuoi_ket_qua += tu + ' '
    chuoi_ket_qua = chuoi_ket_qua.strip()
#Loại bỏ khoảng trắng dư thừa
    return chuoi_ket_qua
#Khởi tạo danh sách từ
danh_sach_tu = ["Đây","là","một","chuỗi","các","từ"]
ket_qua = noi_tu_thanh_chuoi(danh_sach_tu)
print("Chuỗi kết quả là:", ket_qua)