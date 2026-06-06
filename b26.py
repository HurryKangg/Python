#Viết chương trình để sắp xếp danh sách theo thứ tự giảm dần
#dùng sort(reverse=True) để dùng cho sắp xếp thứ tự giảm dần
#shuffle() từ module random để xáo trộn danh sách
import random
#Danh sách
danh_sach = [12,45,6,778,45,14,68,9,43]
#in danh sách
print("Danh sách ban đầu: ",danh_sach)
random.shuffle(danh_sach)
print("Danh sách lúc sau khi được xáo trộn: ",danh_sach)
danh_sach.sort(reverse=True)
print("Danh sách lúc sau khi sắp xếp giảm dần",danh_sach)