while True:
    user_input = input("Введите число: → ")

    if user_input == "exit":
        print("Выход из программы...")
        break

    if user_input.lstrip('-').isdigit():
        clean_num = user_input.lstrip('-')
        print(f"В этом числе {len(clean_num)} цифры.")
    else:
        print("Ошибка: данные не являются числом.")