# TodoMaster Pro v2.0

✨ The premium console todo application that transforms your task management experience with stunning visuals and enhanced functionality!

## Features

- **Add Task**: Add new tasks with title, description, priority, and tags
- **View Task List**: Display all tasks in a beautiful table format with priorities and tags
- **Update Task**: Modify task details including title, description, priority, and tags
- **Delete Task**: Remove tasks by ID
- **Mark as Complete**: Toggle task completion status
- **Set Priority**: Assign priority levels (High 🔥, Medium ⚡, Low 🌙) to tasks
- **Manage Tags**: Add, remove, or replace tags for tasks
- **Search Tasks**: Find tasks by keyword in title or description
- **Filter Tasks**: Filter by status, priority, or tags
- **Sort Tasks**: Sort by priority, alphabetically, or creation time

## Requirements

- Python 3.13 or higher
- Rich library for enhanced visual experience

## Installation and Setup

1. Clone or download the repository
2. Ensure you have Python 3.13+ installed on your system
3. Install the rich library: `pip install rich`
4. Run the application: `python src/cli/main.py`

## Usage

To run the application, navigate to the project directory and execute:

```bash
python src/cli/main.py
```

The application will display a premium interactive menu with numbered options:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark as Complete
6. Set Priority
7. Manage Tags
8. Search Tasks
9. Apply Filter
10. Sort Tasks
11. Exit

Follow the prompts to perform the desired action.

## Visual Highlights

- **Priority Colors**: 🔥 High (red), ⚡ Medium (yellow), 🌙 Low (blue)
- **Tag Badges**: Colored tags displayed as [work] [home] [health]
- **Beautiful Tables**: Enhanced table format with alignment, borders, and colors
- **Stunning Emojis**: Visual indicators for status and priority
- **Premium Styling**: Rich formatting throughout the interface

## Project Structure

```
todo-app/
├── src/
│   ├── models/
│   │   └── task.py          # Enhanced Task class with priority and tags
│   ├── services/
│   │   └── todo_service.py  # Enhanced task management logic
│   └── cli/
│       └── main.py          # Premium console interface with rich formatting
├── README.md
└── requirements.txt         # Rich library dependency
```

## Architecture

The application follows separation of concerns principle with distinct layers:

- **Models**: Define the data structures (Task class)
- **Services**: Handle business logic (TodoService class)
- **CLI**: Handle user interaction (TodoCLI class)

## UV Setup (Optional)

If you prefer to use UV for package management:

1. Install UV: `pip install uv`
2. Create a virtual environment: `uv venv`
3. Activate the virtual environment: `source .venv/bin/activate` (Linux/Mac) or `source .venv/Scripts/activate` (Windows)
4. Install dependencies: `uv pip install rich`
5. Run the application: `python src/cli/main.py`

## License

This project is available as open source under the terms of the MIT License.