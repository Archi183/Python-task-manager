def show_menu():
    print("=======Task manager=======")
    print("1. Add Task.\n2. View Tasks.\n3. Delete Task.\n4. Exit.")
    return input("\nEnter your choice: ")

def get_title():
    return input("Give name to the task: ")

def show_tasks(tasks):
    if not tasks:
        print("* Add a task first *")
        return
    print("Your current tasks are: ")
    print()
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

def get_del_num():
    return input("Enter the number of the task: ")

def show_message(msg):
    print(msg)