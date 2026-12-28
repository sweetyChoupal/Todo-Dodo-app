# Flask To-Do App

A simple to-do list web app built with Flask and SQLite. Add tasks, view your list, update task details, and delete tasks.

## Features

- Add tasks with a name and description
- View saved tasks and their creation time
- Update or delete tasks

## Requirements

- Python 3
- pip

## Setup

1. Clone this repository and open its folder:

   ```bash
    git clone https://github.com/sweetyChoupal/Todo-Dodo-app.git
    cd Todo-Dodo-app
    ```

2. Create and activate a virtual environment:

   Windows (PowerShell):
   ```
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS/Linux:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install the dependencies:
```
   pip install -r requirements.txt
```

Run locally
Start the app with:
```
python app.py
```


Then open the local address shown in your terminal.

The app stores tasks in a SQLite database file named todo-dodo.db in the project folder. If the database is not present or initialized, the app may need its database table created before it can run.



  Project structure
```text
├── app.py
├── requirements.txt
├── procfile
├── templates/
│   ├── base.html
│   ├── index.html
│   └── update.html
└── static/
```
