import random
print("было загадано числа от 1 до 100 его нужно угадать")
number = random.randint(1,100)
attempts = 0
while True:
    guess = int(input("введите число:"))
    attempts += 1
    if guess < number:
        print("больше")
    elif guess > number:
        print("меньше")
    else:
        print("угадал(а), число:", guess,".попыток",attempts)
        break