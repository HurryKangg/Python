def diemtrungbinhmon(diem):
    return sum(diem)/len(diem)
def tinhdiemtrungbinh(xeploai):
    if xeploai >= 8.5:
        return "Xuất Sắc"
    elif xeploai <= 8:
        return "Giỏi"
    elif xeploai <= 7:
        return "Khá"
    elif xeploai <= 5.5:
        return "Trung Bình"
    else:
        return "Yếu"
try:
    diem = []
    nhap_so_luong_mon = int(input("Nhập số lượng môn học: "))
    if nhap_so_luong_mon <= 0:
        print("Vui lòng nhập số lượng môn lớn hơn 0")
    else:
        for i in range(nhap_so_luong_mon):
            nhap_diem = float(input(f"Môn thứ {i+1}: "))
            if nhap_diem <= 0 and nhap_diem >=100:
                print("Vui lòng nhập thứ tự môn học từ 0 đến 100")
                break
            diem.append(nhap_diem)
            if len(diem) == nhap_so_luong_mon:
                trungbinhmon = diemtrungbinhmon(diem)
                xeploaihocluc = tinhdiemtrungbinh(trungbinhmon)
                print(f"Điểm trung bình môn là: {trungbinhmon:.2f}")
                print(f"Xếp loại: {xeploaihocluc}")
except ValueError:
    print("Vui lòng nhập lại môn học")

