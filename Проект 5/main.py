import random

count = 0

for number in range(10):
    player = int(input("Сделайте ход - 1-камень, 2-ножницы, 3-бумага: "))

    if player == 1:
        print("Ваш ход - камень")
    if player == 2:
        print("Ваш ход - ножницы")
    if player == 3:
        print("Ваш ход - бумага")

    comp = random.randint(1, 3)
    if comp == 1:
        print("Ход компьютера - камень")
    if comp == 2:
        print("Ход компьютера - ножницы")
    if comp == 3:
        print("Ход компьютера - бумага")


    if player == comp:
        print("Ничья!")
    elif player == 1 and comp == 2 or player == 2 and comp == 3 or player == 3 and comp == 1:
        print("Вы победили!")
        count += 1
    else:
        print("Победил компьютер!")

    if count == 3:
        break

print("Мои победы:", count)
