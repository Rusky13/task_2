n = int(input("Введите число месяца от 1 до 12: "))

if n > 0 and n < 13:
    if n == 12 or n < 3:
        print("Зима")
    elif n > 2 and n < 6:
        print("Весна")
    elif n > 5 and n < 9:
        print("Лето")
    elif n > 8 and n < 12:
        print("Осень")
else:
    print("Число не от 1 до 12")
