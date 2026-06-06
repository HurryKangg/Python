#Viết chương trình đẻ tìm từ xuất hiện nhiều nhất trong một chuỗi
def doc_file(file_name):
    #Hàm này để đọc nội dung từ file văn bản
    with open(file_name, 'r', encoding='utf-8') as file:
        noi_dung = file.read()
    return noi_dung
def tim_tu_xuat_hien_nhieu_nhat(file_name):
    #Hàm này để tìm từ xuất hiện nhiều nhất trong một file văn bản
    noi_dung = doc_file(file_name)
    danh_sach_tu = noi_dung.split()
    tu_dem = {}
    for tu in danh_sach_tu:
        if tu in tu_dem:
            tu_dem[tu] += 1
        else:
            tu_dem[tu] = 1
    tu_nhieu_nhat = max(tu_dem, key=tu_dem.get)
    return tu_nhieu_nhat, tu_dem[tu_nhieu_nhat]
file_name = 'vanban.txt'
tu_nhieu_nhat, so_lan_xuat_hien= tim_tu_xuat_hien_nhieu_nhat(file_name)
print(f"Từ xuất hiện nhiều nhất là: '{tu_nhieu_nhat}' với số lần xuất hiện là: {so_lan_xuat_hien}")

#Cách 2: Sử dụng Counter từ collections
from collections import Counter
def tim_tu_xuat_hien_nhieu_nhat(file_name):
    #Hàm này để tìm từ xuất hiện nhiều nhất trong một file văn bản sử dụng Counter
    noi_dung = doc_file(file_name)
    danh_sach_tu = noi_dung.split()
    danh_sach_tu = [tu.lower().strip('.,!?:;(){}[]') for tu in danh_sach_tu]
    #Sử dụng Counter để đếm số lần xuất hiện của mỗi từ
    tu_dem = Counter(danh_sach_tu)
    tu_nhieu_nhat, so_lan_xuat_hien = tu_dem.most_common(1)[0]
    return tu_nhieu_nhat, so_lan_xuat_hien
file_name = 'vanban.txt'
#Gọi hàm và in kết quả
tu_nhieu_nhat, so_lan_xuat_hien = tim_tu_xuat_hien_nhieu_nhat(file_name)
print(f"Từ xuất hiện nhiều nhất là: '{tu_nhieu_nhat}' với số lần xuất hiện là: {so_lan_xuat_hien}")
