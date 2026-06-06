#Viết chương trình để tìm hợp của hai set
#Khưởi tạo set ban đầu
my_set1 = {'grape','apple','banana'}
my_set2 = {'durian','pineapple','watermelon'} 
print("Set 1: ", my_set1)
print("Set 2: ", my_set2)
#Tìm union() là | của hai set
set_union = my_set1 | my_set2
print("Set được hợp của hai set là: ", set_union)