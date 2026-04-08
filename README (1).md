# ✅ Task Manager CLI

A simple command-line task manager written in Python. Add, view, edit, prioritise, and track your tasks — all from the terminal, with persistent storage between sessions.

---

## Features

- **Add tasks** with a name and priority level (Urgent, Standard, or Low)
- **View tasks** sorted by priority and completion status, with colour-coded output
- **Edit tasks** — update the name, priority, or status of any task
- **Mark tasks complete** quickly from the task list
- **Delete tasks** you no longer need
- **Persistent storage** — tasks are saved to a local `tasks.json` file automatically

---

## Getting Started

### Prerequisites

- Python 3.x (no external libraries required)

### Installation

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### Running the App

```bash
python task_manager.py
```

---

## Usage

On launch, you'll be presented with the main menu:

```
Welcome to your task manager!

1. Add
2. View
3. Edit
4. Mark tasks complete
5. Delete
6. Exit
```

Enter the number corresponding to the action you want to perform.

### Colour Coding (Terminal)

| Colour | Meaning |
|--------|---------|
| 🟢 Green | Task is complete |
| 🔴 Red | Task is incomplete or marked Urgent |
| ⚪ White | Standard or Low priority tasks |

---

## Data Storage

Tasks are automatically saved to a `tasks.json` file in the same directory as the script. This file is created on first use and updated after every change.

---

## Project Structure

```
.
├── task_manager.py   # Main application script
├── tasks.json        # Auto-generated task data (created on first run)
└── README.md
```

---

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## License

[MIT](https://choosealicense.com/licenses/mit/)
