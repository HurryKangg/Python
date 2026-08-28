#math
import  math as m

#hằng số pi và e
print("pi = {}".format(m.pi))
print("e = {}".format(m.e))
x = float(input("Enter a number: "))
#Nhóm làm tròn
print("ceil({}) = {}".format(x,m.ceil(x))) #Làm tròn LÊN 4.3 -> 5
print("floor({}) = {}".format(x,m.floor(x))) #Làm tròn XUỐNG 4.9 -> 4
print("trunc({}) = {}".format(x,m.trunc(x))) #Cắt bỏ thập phân 2.42 -> 2
#Nhóm toán
print("|{}| = {}".format(x,m.fabs(x))) #Giá trị tuyệt đối |-9| = 9
print("exp({}) = {}".format(x,m.exp(x)))
print("log({}) = {}".format(x,m.log(x)))
print("sqrt({}) = {}".format(x,m.sqrt(x)))
print("pow({},{}) = {}".format(x,2,m.pow(x,2)))
