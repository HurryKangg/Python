#Viết chương trình để tìm tất các từ dài nhất trong một chuỗi
#Cách 1:
def doc_file(file_name):
    #Hàm này để đọc nội dung từ file văn bản
    with open(file_name, 'r', encoding='utf-8') as file:
        noi_dung = file.read()
    return noi_dung
def tim_tu_dai_nhat(file_name):
    #Hàm này để tìm tất cả các từ dài nhất trong chuỗi
    noi_dung = doc_file(file_name)
    danh_sach_tu = noi_dung.split()
    #Tìm độ dài của từ dài nhất
    do_dai_max = 0
    for tu in danh_sach_tu:
        if len(tu) > do_dai_max:
            do_dai_max = len(tu)
    #Tìm tất cả các từ có độ dài bằng độ dài từ dài nhất
    tu_dai_nhat = [tu for tu in danh_sach_tu if len(tu) == do_dai_max]
    return tu_dai_nhat
file_name = 'vanban.txt'
ket_qua = tim_tu_dai_nhat(file_name)
print("Các từ dài nhất trong chuỗi là: ", ket_qua)


#Cách 2:Sử dụng hàm max() với key
def doc_file(file_name):
    #Hàm này để đọc nội dung từ file văn bản
    with open(file_name, 'r', encoding='utf-8') as file:
        noi_dung = file.read()
    return noi_dung
def tim_tu_dai_nhat(file_name):
    #Hàm này để tìm tất cả các từ dài nhất trong chuỗi
    noi_dung = doc_file(file_name)
    danh_sach_tu = noi_dung.split()
    #Tìm độ dài của từ dài nhất sử dụng hàm max() với key
    do_dai_max = len(max(danh_sach_tu, key=len))
    #Tìm tất cả các từ có độ dài bằng độ dài từ dài nhất
    tu_dai_nhat = [tu for tu in danh_sach_tu if len(tu) == do_dai_max]
    return tu_dai_nhat
file_name = 'vanban.txt'
ket_qua = tim_tu_dai_nhat(file_name)
print("Các từ dài nhất trong chuỗi là: ", ket_qua)