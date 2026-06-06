#Viết chương trình để tạo đối tượng từ lớp học sinh
class HocSinh:
    def __init__(self, ten, tuoi, lop, truong, diem_tb, dia_chi):
        self.ten = ten
        self.tuoi = tuoi
        self.lop = lop
        self.truong = truong
        self.diem_tb = diem_tb
        self.dia_chi = dia_chi
    def hien_thi_thong_tin(self):
        print(f"Học Sinh: {self.ten}")
        print(f"Tuổi: {self.tuoi}")
        print(f"Lớp: {self.lop}")
        print(f"Trường: {self.truong}")
        print(f"Điểm trung bình: {self.diem_tb}")
        print(f"Địa chỉ: {self.dia_chi}")
    def xep_loai(self):
        if self.diem_tb >= 8.5:
            return "Giỏi"
        elif self.diem_tb >= 6.5:
            return "Khá"
        elif self.diem_tb >= 5.0:
            return "Trung Bình"
        else:
            return "Yếu"
#Tạo đối tượng học sinh
hs1 = HocSinh("Huỳnh Võ Anh Khang", 18, "12D4", "Cao Đẳng Kinh Tế-Kỹ Thuật", 9, "TPHCM")
hs2 = HocSinh("Lưu Đức Vỹ", 26, "12D4", "Cao Đẳng Kinh Tế-Kỹ Thuật", 9.4, "TPHCM")
hs3 = HocSinh("Nguyễn Diệp Khánh Phúc", 19, "12D4", "Cao Đẳng Kinh Tế-Kỹ Thuật", 8, "TPHCM")
#Tạo danh sách các đối tượng học sinh 
danh_sach_doi_tuong = [hs1, hs2, hs3]
for hocsinh in danh_sach_doi_tuong:
    hocsinh.hien_thi_thong_tin()
    print(f"Xếp loại: {hocsinh.xep_loai()}")
    print("------")