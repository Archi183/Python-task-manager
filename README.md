# Task Manager

A simple command-line Task Manager built with Python.

This project was created to practice professional Python project structure, module organization, and JSON file persistence.

This project was built as part of my journey toward becoming a Python Backend Developer.

---

## Features

- Add tasks
- View tasks
- Delete tasks
- Automatic saving to JSON
- Tasks persist after closing the application

---

## Project Structure

```
project/
│
├── app/
│   ├── main.py
│   ├── menu.py
│   ├── storage.py
│   ├── task_manager.py
│   └── tasks.json
│
├── tests/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Requirements

- Python 3
- JSON
- Standard Library

---

## How to Run

1. Clone the repository.

2. Open the project folder.

3. Run:

```
bash:
python app/main.py
```

---

## What I Learned

While building this project I practiced:

- Modular project structure
- Separation of concerns
- Working with multiple Python modules
- Reading and writing JSON files
- Error handling
- Basic software architecture

---

## Future Improvements

- Edit existing tasks
- Mark tasks as completed
- Due dates
- Task priorities
