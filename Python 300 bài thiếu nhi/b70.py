#Viết chương trình để nối các từ thành một chuỗi
#dùng join() để nối các chuỗi lại
word_str = 'dino, t-rex, tera,'
print("Chuỗi thứ nhất: ", word_str)
word_str1 = 'basa, dril, peta'
print("Chuỗi thứ hai: ", word_str1)
word_str_join = ' '.join([word_str,word_str1])
print("Chuỗi được nối lại là: ", word_str_join)

word_str2 = ["hello", "world", "my", "name", "is", "khang"]
print("Chuỗi thứ ba: ", word_str2)
word_str_join1 = ' '.join(word_str2)
print("Chuỗi sau khi nối: ", word_str_join1)