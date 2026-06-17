user_input = input("Введите число: ")

if user_input.isdigit() and int(user_input) > 0:
    num = int(user_input)
    if num % 2 == 0:
        print(f"Число {num} является четным")
    else:
        print(f"Число {num} не является четным")
else:
    print("Ошибка: введено не число")