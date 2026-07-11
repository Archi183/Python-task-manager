def show_menu():
    print("1. Add Task.\n2. View Tasks.\n3. Delete Task.\n4. Exit.")
    choice = input("\nEnter your choice: ")
    return choice

def get_title():
    task_title = input("Give name to the task: ")
    return task_title