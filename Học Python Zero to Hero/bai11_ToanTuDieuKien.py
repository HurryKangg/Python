# a = 4
# b = 5
# if(a > b):
#     print("a > b")
# else:
#     print("a < b")
#
# x = "ĐÚNG" if(5 < 4) else "SAI"
# print(x)
#
# x = input("Nhập vào số nguyên: ")
# x = int(x)
#
# kq = "Chẵn" if(x %2 == 0) else "Lẻ"
# print(kq)
#
import random

#
# name = input("Nhập vào số bạn muốn đoán: ")
# name = int(name)
#
# kq = random.randint(1, 10)
# if(name == kq):
#     print("Bạn đoán đúng")
# else:
#     print("Bạn đoán sai")

option = ['rock', 'paper', 'scissors']
robot = random.choice(option)
player = None;

while player not in option:
    player = input("Choose (rock, paper, scissors): ")

print("You chose: " + player)
print("Robot chose: " + robot)

if player == robot:
    print("Draw")
elif player == 'rock' and robot == 'paper':
    print("You win")
elif player == 'paper' and robot == 'rock':
    print("You win")
elif player == 'scissors' and robot == 'paper':
    print("You win")
else:
    print("You lose")

