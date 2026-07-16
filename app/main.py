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
                menu.add_success_msg()
                menu.save_success_msg()
            case 2:
                print()
                tasks = task_manager.view_tasks()
                menu.show_tasks(tasks)
            case 3:
                try:
                    print()
                    task_number = int(menu.get_del_num())  
                    task_manager.delete_task(task_number)
                    menu.delete_success_msg()
                    menu.save_success_msg()
                except ValueError:
                    print()
                    menu.value_error_msg()
                    continue
                except IndexError:
                    print()
                    menu.index_error_msg()
                    continue
            case 4:
                menu.app_exit()
                break
    

if __name__ == "__main__":
    main()