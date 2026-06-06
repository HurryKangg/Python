#Viết Chương trình kiểm tra một chuỗi có phải là palidrome ko
def lenh_palidrome(s):
    #Chuyển tất cả ký tự về chữ thường và loại bỏ các ký tự không phải chữ cái và số
    s = ''.join(char.lower() for char in s if char.isalnum())
    #So sánh chuỗi với chuộ đảo ngược của nó
    return s == s[::-1]
nhap_chuoi = input("Nhập một chuỗi: ")

if lenh_palidrome(nhap_chuoi):
    print(f'"{nhap_chuoi}" là palidrome.')
else:
    print(f'"{nhap_chuoi}" không phải là palidrome')