tasks = []

def push_task(task):
    tasks.append(task)

def get_tasks():
    return tasks.copy()

def pop_task(task_index):
    tasks.pop(task_index)