def ToDoList():
    ToDo = []

    try:
        with open("D:\\zadania.txt", "r", encoding="utf-8") as odczyt:
            for line in odczyt:
                clean_quest = line.strip()
                ToDo.append(clean_quest)
    except FileNotFoundError:
        print("Brak pliku o ścieżce D:\\zadania.txt, zaczynam z pustą lustą!")

    while True:
        choice = input("=====Menu=====\n1. Dodaj zadanie \n2. Wyświetl listę zadań \n3. Usuń zadanie \n4. Zakończ\n==============\nOpcja: ").strip()

        if choice == "4":
            print("Zamykam aplikację!")
            with open("D:\\zadania.txt", "w", encoding="utf-8") as zapis:
                for quest in ToDo:
                    zapis.write(quest + "\n")
            break
        
        elif choice == "1":
            quest = input("Opisz zadanie!\n").strip()
            ToDo.append(quest)

        elif choice == "2":
            if len(ToDo) == 0:
                print("Lista zadań jest pusta!")
            else:
                print("Twoje zadania:")
                for idx, quest in enumerate(ToDo, 1):
                    print(f"{idx}. {quest}")

        elif choice == "3":
            remove_text = input("Wybierz zadanie do usunięcia\n").strip()
            try:
                rem = int(remove_text)

                if 1 <= rem <= len(ToDo):
                    ToDo.pop(rem - 1)
                    print(f"Zadanie {rem} zostało usunięte!")

                else:
                    print("Nie ma zadania o takim numerze!")

            except ValueError:
                print("Błąd! Wpisz cyfrę, a nie słowo!")

        else:
            print("Błąd! Nie ma takiej opcji. Spróbuj inną!")

ToDoList()