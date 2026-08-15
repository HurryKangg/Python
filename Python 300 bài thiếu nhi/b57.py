#Viết chương trình để tìm giao của hai set
#Khưởi tạo set ban đầu
my_set1 = {'grape','pear','banana'}
my_set2 = {'durian','banana','pear'} 
print("Set 1: ", my_set1)
print("Set 2: ", my_set2)
#Sử dụng intersection() là &
intersection_set = my_set1.intersection(my_set2)
print("Set được giao của hai set là:",intersection_set)