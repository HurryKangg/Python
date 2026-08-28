#Toán tử so sánh
# ==, !=, >, <, >=, <=
# x = 20
# y = 10
print("Ví dụ về so sánh:")
x = int(input("x: "))
y = int(input("y: "))
print("{} == {} = {}".format(x, y, x == y))
print("{} != {} = {}".format(x, y, x != y))
print("{} > {} = {}".format(x, y, x > y))
print("{} < {} = {}".format(x, y, x < y))
print("{} >= {} = {}".format(x, y, x >= y))
print("{} <= {} = {}".format(x, y, x <= y))

#Toán tử logic
print("Ví dụ về toán tử: ")
z = int(input("z: "))
#x = 10 , y = 15, z = 9
print("({} < {}) and ({} < {}) = {}".format(z,y,y,z,(x<y) and (y<z))) #10<15=> true and 15<9=>false => false
print("({} < {}) or ({} < {}) = {}".format(z,y,y,z,(x<y) or (y<z))) #10<15=> true or 15<9=>false => true
print("not ({} > {}) = {}".format(x,z,not (x > z))) #not 10>z=>true = not(true) = false
