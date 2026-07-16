def show_menu():
    print("=======Task manager=======")
    print("1. Add Task.\n2. View Tasks.\n3. Delete Task.\n4. Exit.")
    choice = input("\nEnter your choice: ")
    return choice

def get_title():
    task_title = input("Give name to the task: ")
    return task_title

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

def add_success_msg():
    print("* Task has been added successfully *")

def delete_success_msg():
    print("* Task has been deleted successfyully *")

def save_success_msg():
    print("* Tasks have been saved successfully *")

def value_error_msg():
    print("* Pls enter a number *")

def index_error_msg():
    print("* Pls enter a valid number *")

def app_exit():
    print("* App closed *")