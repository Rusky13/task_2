n = float(input("Введите температуру: "))
degree = input("Введите единицу измерения (c или f): ")

if degree.lower() == 'c' or degree.lower() == 'f':
    if degree.lower() == 'c':
        fahrenheit = (n * 9 / 5) + 32
        print("Температура по фаренгейту: ", fahrenheit)
    else:
        celsius = (n - 32) * 5 / 9
        print("Температура по цельсию: ", celsius)
else:
    print('Не вверная единица измерения')