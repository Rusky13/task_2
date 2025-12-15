n = int(input("Введите код символа ASCII (0-127):"))
if n >= 0 and n < 128:
    if (n >= 65 and n <= 90) or (n>=97 and n <=122):
        print("Это буква: ", chr(n))
    else:
        print("Это символ: ", chr(n))
else:
    print("Это не код ASCII")