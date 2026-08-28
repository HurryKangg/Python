#Viết chương trình để thêm thuộc tính cho lớp học sinh
class HocSinh:
    def __init__(self, ten, tuoi, truong, lop, diem_tb, dia_chi):
        self.ten = ten
        self.tuoi = tuoi
        self.truong = truong
        self.lop = lop
        self.diem_tb = diem_tb
        self.dia_chi = dia_chi
    def HeThongThongTin(self):
        print(f"Học Sinh Tên Là: {self.ten}")
        print(f"Tuổi Là: {self.tuoi}")
        print(f"Trường Là: {self.truong}")
        print(f"Lớp Là: {self.lop}")
        print(f"Điểm trung bình Là: {self.diem_tb}")
        print(f"Địa chỉ nhà Là: {self.dia_chi}")
    def diem_trung_binh(self):
        if self.diem_tb >= 8.5:
            return "Học Sinh Giỏi"
        elif self.diem_tb >= 6.5:
            return "Học Sinh Khá"
        elif self.diem_tb >= 5:
            return "Học Sinh Trung Bình"
        else:
            return "Học Sinh Yếu"
if __name__ == "__main__":
    hs = HocSinh("Huỳnh Võ Anh Khang", 18, "Trường Cao Đẳng Kinh Tế-Kỹ Thuật TPHCM", '12D4', 8.24, 'Đường Lò Gốm')
    hs.HeThongThongTin()
    print(f"Xếp Loại: {hs.diem_trung_binh()}")