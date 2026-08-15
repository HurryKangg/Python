#Viết chương trình để lấy ngày và giờ hiện tại
from datetime import datetime
def lay_ngay_gio_hien_tai():
    #Hàm để lấy ngày và giờ hiện tại
    #Lấy thời gian hiện tại
    hientai = datetime.now()
    #Định dạng ngày và giờ hiện tại
    ngaygiohientai = hientai.strftime("%d-%m-%y %H:%M:%S")
    return ngaygiohientai
#Gọi hàm và in kết quả
print("Ngày và giờ hiện tại là: ", lay_ngay_gio_hien_tai())