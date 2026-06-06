#Viết chương trình để lấy ngày hiện tại
from datetime import datetime
def lay_ngay_thang_nam_phut_giay_hien_tai():
    #Hàm để lấy ngày, thang, năm , giờ, phút, giây hiện tại và xuất ra từng dòng
    #Lấy thời gian hiện tại
    hientai = datetime.now()
    #Truy xuất từng thành phần, ngày, tháng, năm, giờ, phút, giây 
    nam = hientai.year
    thang = hientai.month
    ngay = hientai.day
    gio = hientai.hour
    phut = hientai.minute
    giay = hientai.second
    #in ra từng thành phần
    print("Năm hiện tại là:", nam)
    print("Tháng hiện tại là:", thang)
    print("Ngày hiện tại là:", ngay)
    print("Giờ hiện tại là:", gio)
    print("Phút hiện tại là:", phut)
    print("Giây hiện tại là:", giay)
lay_ngay_thang_nam_phut_giay_hien_tai()