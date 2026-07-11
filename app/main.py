import menu, task_manager

def main():
    try:
        user_choice = int(menu.show_menu())
    except ValueError:
        print("pls enter a number.")
        return

    match user_choice:
        case 1:
            task = menu.get_title()
            task_manager.add_task(task)
        case 2:
            pass
        case 3:
            pass
        case 4:
            return
    

if __name__ == "__main__":
    main()