def danhsachsonguyento(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n %i == 0:
            return False
    return True
def bangdanhsach():
    for so in range(1,101):
        if danhsachsonguyento(so):
            print(so, end=' ')
    print()
bangdanhsach()