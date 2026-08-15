#Viết chương trình để truy cập thuộc tính của đối tượng
#dùng truy cập và thay đổi giá trị các thuộc tính public
#truy cập và thay đổi giá trị các thuộc tính private thông qua các phương thức getter và setter
class HocSinh:
    def __init__(self, ten, tuoi, diem_tb, dia_chi):
        self.ten = ten #Thuộc tính public
        self._tuoi = tuoi #Thuộc tính private
        self.diem_tb = diem_tb #Thuộc tính public
        self.__dia_chi = dia_chi #Thuộc tính private(name mangling)
    def hien_thi_thong_tin(self):
        print(f"Học Sinh: {self.ten}")
        print(f"Tuổi: {self._tuoi}")
        print(f"Điểm trung bình: {self.diem_tb}")
        print(f"Địa chỉ là: {self.__dia_chi}")
    def xep_loai(self):
        if self.diem_tb >= 8.5:
            return "Giỏi"
        elif self.diem_tb >= 6.5:
            return "Khá"
        elif self.diem_tb >= 5.0:
            return "Trung Bình"
        else:
            return "Yếu"
    #Getter cho thuộc tính private_tuoi
    @property
    def tuoi(self):
        return self._tuoi
    #Setter cho thuộc tính private_tuoi
    @tuoi.setter
    def tuoi(self, tuoi_moi):
        if tuoi_moi > 0:
            self._tuoi = tuoi_moi
        else:
            print("Tuổi Không Hợp Lệ! ")
    #Getter cho thuộc tính private__dia_chi
    def get_dia_chi(self):
        return self.__dia_chi 
    def set_dia_chi(self, dia_chi_moi):
        self.__dia_chi = dia_chi_moi
#Tạo đối tượng của học sinh
hs = HocSinh("Huỳnh Anh Khang", 13, 8.7, "TP HÀ NỘI")
print(f"Trước khi thay đổi: Tên - {hs.ten}, Điểm trung bình - {hs.diem_tb}")
hs.ten = "Huỳnh Võ Anh Khang"
hs.diem_tb = 9.2
print(f"Sau khi thay đổi: Tên - {hs.ten}, Điểm trung bình - {hs.diem_tb}")
print("--")
#Truy cập và thay đổi giá trị các thuộc tính private qua getter và setter
print(f"Trước khi thay đổi: Tuổi - {hs.tuoi}, Địa chỉ - {hs.get_dia_chi()}")
hs.tuoi = 18
hs.set_dia_chi("TPHCM")
print(f"Sau khi thay đổi: Tuổi - {hs.tuoi}, Địa chỉ - {hs.get_dia_chi()}")
print("--")
#Hiển thị thông tin học sinh
hs.hien_thi_thong_tin()