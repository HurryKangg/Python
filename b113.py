#Viết chương trình để lấy thời gian hiện tại
from datetime import datetime
def lay_ngay_thang_nam_phut_giay_hien_tai():
    #Hàm để lấy thời gian hiện tại và xuất ra từng dòng định dạng 24 giờ và 12 giờ
    #Lấy thời giann hiện taik
    hientai = datetime.today()
    #Định dạng 24 giờ
    thoigian24gio = hientai.strftime("%H:%M:%S")
    #Định dạng 12 giờ(AM/PM)
    thoigian12gio = hientai.strftime("%I:%M:%S %p")
    return thoigian24gio, thoigian12gio
#Gọi hàm và in kết quả
gio24, gio12 = lay_ngay_thang_nam_phut_giay_hien_tai()
print("Thời gian hiện tại (định dạng 24 giờ) là: ", gio24)
print("Thời gian hiện tại (định dạng 12 giờ) là: ", gio12)