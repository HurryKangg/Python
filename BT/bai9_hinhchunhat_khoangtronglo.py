chieu_dai = int(input("Nhap chieu dai: "))
chieu_rong = int(input("Nhap chieu rong: "))
for i in range(chieu_rong):
    if i == 0 or i == chieu_rong - 1:
        print("*" * chieu_dai)
    else:
        khoangtrang = " " * (chieu_dai - 2)
        print("*" + khoangtrang + "*")