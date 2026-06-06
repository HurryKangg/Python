#Viết chương trình để ghi đè phương thức của lớp cha
class nguoi:
    def __init__(self, ten, tuoi):
        self.ten = ten
        self.tuoi = tuoi
    def hien_thi_thong_tin(self):
        print(f"Tên tui là: {self.ten}")
        print(f"Tuổi tui là: {self.tuoi}")
    #Định nghĩa lớp HocSinh kế thừa từ nguoi
class HocSinh(nguoi):
    def __init__(self, ten, tuoi, lop, diem_tb):
        super().__init__(ten, tuoi)
        self.lop = lop
        self.diem_tb = diem_tb
    def hien_thi_thong_tin(self):
        super().hien_thi_thong_tin()
        print(f"Lớp: {self.lop}")
        print(f"Điểm trung bình: {self.diem_tb}")
hs = HocSinh("Huỳnh Võ Anh Khang", 18, "12D4", 8.6)
hs.hien_thi_thong_tin()