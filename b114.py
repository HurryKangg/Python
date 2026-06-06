#Viết chương trình để chuyển đổi định dạng ngày tháng
from datetime import datetime

def chuyen_doi_dinh_dang_ngay_thang(ngaythang, dinhdangcu, dinhdangmoi):
    #Hàm để chuyển đổi định dạng ngày tháng
    #Chuyển đổi chuỗi ngày tháng thành đối tượng datetime
    ngaythangobj = datetime.strptime(ngaythang, dinhdangcu)
    #Chuyển đổi đối tượng datetime thành chuỗi theo định dang mới
    ngaythangmoi = ngaythangobj.strftime(dinhdangmoi)
    return ngaythangmoi
#định dạng cũ và mơi                   
ngaythangcu = "25-12-2024"
dinhdangcu = "%d-%m-%Y"
dinhdangmoi = "%Y/%m/%d"
#Gọi hàm và in kết quả
ngaythangmoi = chuyen_doi_dinh_dang_ngay_thang(ngaythangcu,dinhdangcu,dinhdangmoi)
print("Ngày tháng mới theo định dạng mới: ", ngaythangmoi)
