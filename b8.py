def danhsachsonguyen(so):
    sochan = 0
    sole = 0
    for So in so:
        if So %2 == 0:
            sochan += 1
        else:
            sole += 1
    return sochan,sole
try:
    nhapso = input("Nhập số:")
    so = [int(nhap_so) for nhap_so in nhapso.split()]
    so_chan, so_le = danhsachsonguyen(so)
    print(f"Số lượng số chẵn: {so_chan}")
    print(f"Số lượng số lẻ: {so_le}")
except ValueError:
    print("Vui lòng nhập lại số")