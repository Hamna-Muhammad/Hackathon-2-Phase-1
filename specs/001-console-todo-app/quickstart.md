# Quickstart Guide: Console Todo Application

## Running the Application

1. Ensure you have Python 3.13+ installed on your system
2. Navigate to the project directory
3. Run the application with the command:
   ```bash
   python src/main.py
   ```

## Using the Application

1. The application will display an interactive menu with numbered options
2. Select an option by entering the corresponding number
3. Follow the prompts to perform the desired action

### Available Options:
- **1. Add Task**: Enter a title (required) and description (optional) for the new task
- **2. View Task List**: Display all tasks with their ID, title, description, and status
- **3. Update Task**: Enter the task ID and provide new title/description
- **4. Delete Task**: Enter the task ID to remove the task
- **5. Mark as Complete**: Enter the task ID to toggle its completion status
- **6. Exit**: Quit the application

## Example Workflow

1. Start the application
2. Select "1. Add Task" to create a new task
3. Enter a title like "Buy groceries" and optionally a description
4. Select "2. View Task List" to see your tasks
5. Select "5. Mark as Complete" to mark your task as done
6. Select "6. Exit" when finished

## Error Handling

- If you enter an invalid task ID, the application will show an error message
- If you enter an invalid menu option, the application will prompt you again
- All error messages are designed to be clear and actionable