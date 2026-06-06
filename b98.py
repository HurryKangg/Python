#Viết chương trình để bắt đầu nhiều lỗi cùng lúc
def catch_mutiple_exception(x,y):
    try:
        result = x/y
        print(result)
    except ZeroDivisionError as e:
        print("Caught an exception:", e)
    except TypeError as e:
        print("Caught an exception:",e)
catch_mutiple_exception(10,0)
catch_mutiple_exception(10,"zero")