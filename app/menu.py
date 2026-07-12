def show_menu():
    print("1. Add Task.\n2. View Tasks.\n3. Delete Task.\n4. Exit.")
    choice = input("\nEnter your choice: ")
    return choice

def get_title():
    task_title = input("Give name to the task: ")
    return task_title

def value_error_msg():
    print("Pls enter a number")

def show_tasks(tasks):
    if not tasks:
        print("* Add a task first *")
        return
    print("Your current tasks are: ")
    print()
    for task in tasks:
        print(f"- {task}")