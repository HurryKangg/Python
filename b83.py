#Viết chương trình để thêm phương thức cho lớp học sinh
class HocSinh:
    def __init__(self, ten, tuoi, truong, lop, dia_chi, diem_tb):
        self.ten = ten
        self.tuoi = tuoi
        self.truong = truong
        self.lop = lop
        self.dia_chi = dia_chi
        self.diem_tb = diem_tb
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
        #phương thức được thêm mới
    def cap_nhat_thong_tin(self, diem_moi):
        """Phương thức để cập nhật điểm trung bình của học sinh"""
        self.diem_tb = diem_moi
        print(f"Điểm trung bình mới của học sinh {self.ten} là: {self.diem_tb}")
    def loi_chao(self):
        print(f"Xin chào ! tôi tên là {self.ten} và tôi học lớp 12. Rất vui được gặp bạn!")
hs = HocSinh("Huỳnh Võ Anh Khang", 18, "Trường Cao Đẳng Kinh Tế-Kỹ Thuật TPHCM", '12D4',  'Thành Phố Hồ Chí Mính', 8.24,)    
hs.HeThongThongTin()
print(f"Xếp loại: {hs.diem_trung_binh()}")
hs.cap_nhat_thong_tin(9.4)