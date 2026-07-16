import storage

def add_task(task):
    storage.push_task(task)
    storage.save_json()

def view_tasks():
    return storage.get_tasks()

def delete_task(task_index):
    storage.pop_task(task_index-1)
    storage.save_json()