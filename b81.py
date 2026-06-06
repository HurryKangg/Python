#Viết chương trình để tạo một lớp học sinh
class HocSinh:
    def __init__(self, ten, tuoi, lop, truong, diem_tb):
        self.ten = ten
        self.tuoi = tuoi
        self.lop = lop
        self.truong = truong
        self.diem_tb = diem_tb
    def hien_thi_thong_tin(self):
        print(f"Học Sinh: {self.ten}")
        print(f"Tuổi: {self.tuoi}")
        print(f"Lớp: {self.lop}")
        print(f"Trường: {self.truong}")
        print(f"Điểm trung bình: {self.diem_tb}")
    def xep_loai(self):
        if self.diem_tb >= 8.5:
            return "Xuất sấc"
        elif self.diem_tb >= 7.5:
            return "Giỏi"
        elif self.diem_tb >= 6.5:
            return "Khá"
        elif self.diem_tb >= 5.0:
            return "Trung Bình"
        else:
            return "Yếu"
        
hs = HocSinh("Huỳnh Võ Anh Khang", 18, "16DHKHDL03", "HUIT", 9.4)
hs.hien_thi_thong_tin()
print(f"Xếp Loại: {hs.xep_loai()}")