# EdBytes Milestone 4 – To-Do List Saved in JSON

A Python command-line to-do list that saves tasks in `tasks.json`.

## Files
- `todo.py` – add, list and done commands.
- `tasks.json` – sample saved task data.
- `session.txt` – sample session and missing-file test.
- `README.md` – project instructions.
- `.gitignore` – ignores Python cache files.

## Commands
Add:
```bash
python todo.py add "Finish assignment"
```
List:
```bash
python todo.py list
```
Complete task 1:
```bash
python todo.py done 1
```

Tasks load at startup and successful changes are saved with `json.dump()`.
Task numbering starts at 1; open tasks show `[ ]`, completed tasks show `[x]`.
Blank titles, non-numeric task numbers and out-of-range numbers are rejected.
If `tasks.json` is missing, the program starts with an empty list.

## Missing-file test
1. Rename `tasks.json` to `tasks_backup.json`.
2. Run `python todo.py list`; it should print `No tasks yet.`
3. Restore the filename to `tasks.json`.

## GitHub
Create a repository named `edbytes-todo-json`, upload all files in this folder,
commit the changes, and submit the repository URL in EdBytes.
