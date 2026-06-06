#Bai toan  khoi tao day so (i = i * i)
n = int(input("Nhap so n: "))
tong = 1
#khởi tạo danh sách rong
d = dict()
for i in range(1,n+1,1):
    d[i] = i * i
print(d)