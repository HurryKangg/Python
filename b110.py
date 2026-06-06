#Viết chương trình để kiểm  tra  một chuỗi có phải là palindrome hay không
def kiem_tra_palindrome(chuoi):
    #Hàm để kiểm tra chuỗi có phải là palindrome không
    chuoi = chuoi.replace(" ","").lower()
    return  chuoi == chuoi[::-1]
#Chuỗi cần kiểm tra
chuoi1 = "A man a plan a canal Panama"
chuoi2 = " Hello  World"
#Gọi hàm và in kết quả
print(kiem_tra_palindrome(chuoi1)) #Kết quả: False
print(kiem_tra_palindrome(chuoi2)) #Kết quả: True

#Cách 2: Sử dụng vòng lặp
def kiem_tra_palindrome(chuoi):
    #Hàm để kiểm tra chuỗi có phải là palindrome không
    chuoi = chuoi.replace(" ","").lower()
    n = len(chuoi)
    for i in range(n//2):
        if chuoi[i] != chuoi[n-i-1]:
            return False
    return True
#Chuỗi cần kiểm tra
chuoi1 = "A man a plan a canal Panama"
chuoi2 = "Hello World"
#Gọi hàm và in kết quả
print(kiem_tra_palindrome(chuoi1)) #Kết quả: True
print(kiem_tra_palindrome(chuoi2)) #Kết quả: False