import menu, task_manager, storage

def main():
    storage.load_tasks()
    print("\n\n")
    menu.show_message("* All tasks get saved autometically after each modification *")
    while True:
        try:
            print()
            user_choice = int(menu.show_menu())
        except ValueError:
            print()
            menu.show_message("* Pls enter a number *")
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
                try:
                    print()
                    task_number = int(menu.get_del_num())  
                    task_manager.delete_task(task_number)
                except ValueError:
                    print()
                    menu.show_message("* Pls enter a number *")
                    continue
                except IndexError:
                    print()
                    menu.show_message("* Pls enter a valid number *")
                    continue
            case 4:
                menu.show_message("* App closed *")
                break
            case _:
                menu.show_message("* Invalid option *")
    

if __name__ == "__main__":
    main()