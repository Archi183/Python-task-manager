import json, os

tasks = []
file_path = "app/tasks.json"

def load_tasks():
    global tasks
    if not os.path.exists(file_path):
        with open(file_path, 'w') as f:
            json.dump([], f)

    with open(file_path, 'r') as file:
        tasks = json.load(file)


def push_task(task):
    tasks.append(task)

def get_tasks():
    return tasks.copy()

def pop_task(task_index):
    tasks.pop(task_index)

def save_json():
    with open(file_path, 'w') as f:
        json.dump(tasks, f)