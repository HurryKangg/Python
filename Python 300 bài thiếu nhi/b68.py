#Viết chương trình để thay thế một từ trong chuỗi bằng từ khác
#nhập chuỗi ban đầu
my_str = "hey, my name is khang nice to meet you!!"
print("Chuỗi ban đầu: ", my_str)
#Nhập vào từ cần thay thế
change_word = input("từ cần thay thế: ")
#Nhập vào từ cần thay thế
replacement_word = input("từ cần được thay thế là: ")
#Thay thế từ dùng replace()
new_str = my_str.replace(change_word,replacement_word)
print(new_str)