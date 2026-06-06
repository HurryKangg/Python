#Viết chương trình để kế thừa từ một lớp cơ bản
class nguoi:
    def __init__(self,ten,tuoi):
        self.ten = ten
        self.tuoi = tuoi
    def hien_thi_thong_tin(self):
        print(f"Tôi tên là: {self.ten}")
        print(f"Tuổi của tôi là: {self.tuoi}")
    #Định nghĩa lớp HocSinh kế thừa từ người
class HocSinh(nguoi):
    def __init__(self, ten, tuoi, lop, diem_tb):
        super().__init__(ten, tuoi)
        self.lop = lop
        self.diem_tb = diem_tb
    def hien_thi_thong_tin(self):
        super().hien_thi_thong_tin()
        print(f"Lớp tôi đang học là: {self.lop}")
        print(f"Điểm trung bình của tôi là: {self.diem_tb}")
        self.__xep_loai()
    def xep_loai(self):
        if self.diem_tb >= 8.5:
            return "Giỏi"
        elif self.diem_tb >= 6.5:
            return "Khá"
        elif self.diem_tb >= 5.0:
            return "Trung bình"
        else:
            return "Yếu"
    def __xep_loai(self):
        loai = self.xep_loai()
        print(f"Xếp Loại: {loai}")
#Tạo đối tượng từ lớp HocSinh
hs = HocSinh("Huỳnh Võ Anh Khang", 18, "12D4", 9.6)
hs.hien_thi_thong_tin()