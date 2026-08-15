#Viết chương trình để tìm phần bù của hai set
#dùng phần bù difference() là sử dụng "-"
my_set1 = {'cherry','apple','banana'}
my_set2 = {'cherry','banana','durian'} 
print("Set 1: ", my_set1)
print("Set 2: ", my_set2)
difference_set = my_set1 - my_set2
print("Phần bù của hai set là:", difference_set)