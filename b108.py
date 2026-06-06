#Viết chương trình đẻ thay thế một từ trong chuỗi băng từ khác
def thay_the_tu(chuoi, tu_cu, tu_moi):
    #Hàm này để thay thế  một từ trong chuỗi bằng từ khácc
    chuoi_moi = chuoi.replace(tu_cu, tu_moi)
    return chuoi_moi
chuoi_ban_dau = "Học Python thật dễ"
print("Chuỗi trước khi thay thế là:", chuoi_ban_dau)
tu_cu = "dễ"
tu_moi = "vui"
chuoi_moi = thay_the_tu(chuoi_ban_dau, tu_cu, tu_moi)
print("Chuỗi sau khi thay thế là:", chuoi_moi)

#Cách 2: Sử dụng biểu thức chính quy re.sub
import re
def thay_the_tu(chuoi, tu_cu, tu_moi):
    #Hàm này để thay thế một từ trong chuỗi bằng từ khác sử dụng re.sub
    chuoi_moi = re.sub(r'\b{}\b' .format(re.escape(tu_cu)), tu_moi, chuoi)
    return chuoi_moi
chuoi_ban_dau = "Học Python thật dễ. Python rất thú vị."
print("Chuỗi trước khi thay thế là:", chuoi_ban_dau)
tu_cu = "Python"
tu_moi = "Java"
chuoi_moi = thay_the_tu(chuoi_ban_dau, tu_cu, tu_moi)
print("Chuỗi sau khi thay thế là:", chuoi_moi)