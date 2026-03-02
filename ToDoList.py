def ToDoList():
    ToDo = load()

    while True:
        choice = input("=====Menu=====\n1. Add task \n2. View tasks \n3. Complete task \n4. Delete task \n5. Exit\n==============\nOption: ").strip()

        if choice == "5":
            print("Closing an app!")
            save(ToDo)
            break
        
        elif choice == "1":
            quest = input("==============\nDescribe your task: ").strip()
            ToDo.append({"name": quest, "done": False})

        elif choice == "2":
            if len(ToDo) == 0:
                print("==============\nTask list is empty!")
            else:
                print("==============\nYour tasks:")
                for idx, quest in enumerate(ToDo, 1):
                    if quest["done"] == True:
                        ended = "[✅]"
                        print(f"{idx}. {ended} {quest['name']}")
                    else:
                        ended = "[❌]"
                        print(f"{idx}. {ended} {quest['name']}")

        elif choice == "3":
            end = input("==============\nChoose task to complete: ")
            try:
                en = int(end)

                if 1 <= en <= len(ToDo):
                    ToDo[en - 1]["done"] = True
                    print(f"Congrats! Task {en} is finished!")
                
                else:
                    print("Task with this number doesn't exist!")

            except ValueError:
                print("Error! input a number, not a word!")

        elif choice == "4":
            remove_text = input("==============\nChoose task to delete: ").strip()
            try:
                rem = int(remove_text)

                if 1 <= rem <= len(ToDo):
                    ToDo.pop(rem - 1)
                    print(f"Task {rem} is successfully deleted!")

                else:
                    print("Task with this number doesn't exist!")

            except ValueError:
                print("Error! input a number, not a word!")

        else:
            print("Error! Option not found!")

def load(): #loading saved data from txt
    try:
        final_list = []

        with open("D:\\ToDo.txt", "r", encoding="utf-8") as reading:
            for line in reading:
                clean_quest = line.strip()
                fragments = clean_quest.split(" | ")
                final_list.append({"name": fragments[0], "done": fragments[1] == "True"})
        return final_list
    except FileNotFoundError:
        print("File D:\\ToDo.txt not found, starting from empty list!")
        return[]

def save(list_to_save): #saving data to txt
    with open("D:\\ToDo.txt", "w", encoding="utf-8") as saving:
        for quest in list_to_save:
            saving.write(f"{quest['name']} | {quest['done']} \n")

ToDoList()