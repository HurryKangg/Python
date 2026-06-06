#Viết chương trình để sử dụng đa hình trong python
#Tạo các lớp con Dog và Cat kế thừa từ Animal và ghi đè phương thức sound
#Tạo các đối tượng từ các lớp Dog và Cat và in ra âm thanh của chúng
class Animal:
    def sound(self):
        return "Animal makes a sound"
class Dog(Animal):
    def sound(self):
        return "Woof!"

class Cat(Animal):
    def sound(self):
        return "Meow!"
    
animals = [Dog(), Cat()]
for animal in animals:
    print(animal.sound())
