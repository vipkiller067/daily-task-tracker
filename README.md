# Daily Task Tracker

A small command-line app for keeping a list of tasks, written in Python with no dependencies. Tasks are saved in a text file, so they are still there the next time you run it.

## Run

You need Python 3.

```bash
git clone https://github.com/vipkiller067/daily-task-tracker.git
cd daily-task-tracker
python task_tracker.py
```

## Usage

Choose an option by typing its number:

```
1. View Tasks
2. Add Task
3. Delete Task
4. Exit
Choose an option: 2
Enter task: Revise linked lists
```

To delete a task, choose `3` and enter the number shown beside it.

Tasks are stored one per line in `tasks.txt`, in the folder you run the app from.

## Tests

```bash
pip install pytest
python -m pytest
```

## Limitations

- Tasks have no due dates, priorities or completed state. You can only add, view and delete them.
- It is designed for one person running one copy at a time.
