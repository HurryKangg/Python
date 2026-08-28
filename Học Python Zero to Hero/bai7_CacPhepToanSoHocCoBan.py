a = int(input("a: "))
print("Kiểu dữ liệu a: ", type(a))
a = float(a)
print(f"Kiểu dữ liệu a: {type(a)}")

b = int(input("b: "))
print("Kiểu dữ liệu b: ", type(b))
b = float(b)
print(f"Kiểu dữ liệu a: {type(b)}")

print("{} + {} = {}".format(a, b, a+b))
print("{} - {} = {}".format(a, b, a-b))
print("{} * {} = {}".format(a, b, a*b))
print("{} / {} = {}".format(a, b, a/b))
print("{} // {} = {}".format(a, b, a%b))

