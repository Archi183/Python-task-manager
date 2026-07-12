import storage

def add_task(task):
    storage.push_task(task)

def view_tasks():
    return storage.get_tasks()