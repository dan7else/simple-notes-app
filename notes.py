try:
    while True:
        print("1. Добавить заметку")
        print("2. Показать заметки")
        print("3. Выход")
        choice = input("Выберите: ")
        if choice == "1":
            note = input("Ввод: ")
            with open("notes.txt", "a", encoding="utf-8") as file:
                file.write(note + "\n")
        elif choice == "2":
            with open("notes.txt", "r") as file:
                content = file.read()
                print(content.upper())
        elif choice == "3":
            print("Готово!")
            break
except:
    print("Что-то случилось не так! Попробуйте позже.")