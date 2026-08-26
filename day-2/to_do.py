todo_list = []

while True:
    print("\n=== TO-DO LIST ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Quit")
    
    choice = input("Choose option (1-4): ")
    
    if choice == "1":
        task = input("Enter task: ")
        todo_list.append(task)
        print("Task added!")
    elif choice == "2":
        if todo_list:
            for i, task in enumerate(todo_list, 1):
                print(f"{i}. {task}")
        else:
            print("No tasks yet!")
    elif choice == "3":
        if todo_list:
            for i, task in enumerate(todo_list, 1):
                print(f"{i}. {task}")
            try:
                index = int(input("Enter task number to remove: ")) - 1
                removed = todo_list.pop(index)
                print(f"Removed: {removed}")
            except:
                print("Invalid task number!")
        else:
            print("No tasks to remove!")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")