#Viết chương trình để xóa một phần tử set
#Khởi tạo mốt set ban đầu
my_set1 = {'Orange','Black','White'}
my_set2 = {'Orange','Black','White'}
#in ra set ban đầu
print("Set ban đầu:", my_set1)
#phương pháp 1: dùng remove() để xóa phần tử khỏi set
my_set1.remove('Orange')
print("Set sau khi xóa phần tử bằng remove():", my_set1)
#phương pháp 2: dùng discard() để xóa phần tử khỏi set
my_set2.discard('Black')
print("Set sau khi xóa phần tử bằng discard():", my_set2)