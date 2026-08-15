#Viết chương trình để gọi phương thức của đối tượng
class HocSinh:
    def __init__(self, ten, tuoi, diem_tb, dia_chi):
        self.ten = ten
        self.tuoi = tuoi
        self.diem_tb = diem_tb
        self.dia_chi = dia_chi
    def hien_thi_he_thong(self):
        print(f"Học sinh tên là: {self.ten}")
        print(f"Tuổi là: {self.tuoi}")
        print(f"Điểm trung bình là: {self.diem_tb}")
        print(f"Địa chỉ là: {self.dia_chi}")
        self.__xep_loai()
    def xep_loai(self):
        if self.diem_tb >= 8.5:
            return "Giỏi"
        elif self.diem_tb >= 6.5:
            return "Khá"
        elif self.diem_tb >= 5:
            return "Trung Bình"
        else:
            return "Yếu"
    def __xep_loai(self):
        """Phương thức private để xếp loại học sinh dựa trên điểm trung bình"""
        loai = self.xep_loai()
        print(f"Xếp loại: {loai}")
hs = HocSinh("Huỳnh Võ Anh Khang", 18, 9.5, "TPHCM")
hs.hien_thi_he_thong()