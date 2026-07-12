import menu, task_manager

def main():
    while True:
        try:
            print()
            user_choice = int(menu.show_menu())
        except ValueError:
            print()
            menu.value_error_msg()
            continue

        match user_choice:
            case 1:
                print()
                task = menu.get_title()
                task_manager.add_task(task)
            case 2:
                print()
                tasks = task_manager.view_tasks()
                menu.show_tasks(tasks)
            case 3:
                print()
                pass
            case 4:
                break
    

if __name__ == "__main__":
    main()