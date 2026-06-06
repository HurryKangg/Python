#Viết chương trình để thêm một phần tử set
#Khởi tạo mốt set ban đầu
my_set  = {'black','white','blue'}
#In ra set ban đầu
print("Set ban đầu:", my_set)
#Phương thức 1: dùng add() để thêm phần tử vào set
my_set.add('red')
print("Set sau khi thêm phần tử bằng add():", my_set)
#Phương thức 2: dùng update() để thêm nhiều phần tử vào set
my_set.update(['green','brown'])
print("Set sau khi thêm phần tử bằng update():", my_set)