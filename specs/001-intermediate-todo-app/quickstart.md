# Quickstart Guide: Intermediate Console Todo Application

## Running the Application

1. Ensure you have Python 3.13+ installed on your system
2. Install the rich library: `pip install rich`
3. Navigate to the project directory
4. Run the application with the command:
   ```bash
   python src/main.py
   ```

## Using the Enhanced Application

1. The application will display an enhanced interactive menu with numbered options
2. Select an option by entering the corresponding number
3. Follow the prompts to perform the desired action

### Available Options:
- **1. Add Task**: Enter a title (required), description (optional), priority, and tags for the new task
- **2. View Task List**: Display all tasks in enhanced table format with ID, Priority, Title, Tags, Description, and Status
- **3. Update Task**: Enter the task ID and provide new title/description/priority/tags
- **4. Delete Task**: Enter the task ID to remove the task
- **5. Mark as Complete**: Enter the task ID to toggle its completion status
- **6. Set Priority**: Enter the task ID and select priority level (High 🔥, Medium ⚡, Low 🌙)
- **7. Manage Tags**: Enter the task ID and add/remove tags
- **8. Search Tasks**: Enter a keyword to search across titles and descriptions
- **9. Filter Tasks**: Apply filters by status, priority, or tags
- **10. Sort Tasks**: Choose sorting option (by priority, alphabetically, creation time)
- **11. Exit**: Quit the application

## Example Workflow

1. Start the application
2. Select "1. Add Task" to create a new task with priority and tags
3. Enter a title like "Buy groceries", set priority to "High", and add tags like "shopping,home"
4. Select "2. View Task List" to see your tasks in the enhanced table format
5. Select "6. Set Priority" to change a task's priority level
6. Select "7. Manage Tags" to add or remove tags from a task
7. Select "8. Search Tasks" to find tasks by keyword
8. Select "9. Filter Tasks" to view only specific tasks
9. Select "10. Sort Tasks" to organize tasks by your preference
10. Select "11. Exit" when finished

## Enhanced Features

### Priorities
- Tasks can have one of three priority levels: High (🔥), Medium (⚡), Low (🌙)
- High priority tasks are displayed prominently
- Tasks can be sorted by priority

### Tags
- Tasks can have multiple tags for categorization
- Tags are displayed as colored badges
- Tasks can be filtered by tags

### Search & Filter
- Search across task titles and descriptions
- Filter by status (completed/pending), priority, or tags
- Combine multiple filters for precise results

### Sort Options
- Sort by priority (high first)
- Sort alphabetically by title
- Sort by creation time

## Error Handling

- If you enter an invalid task ID, the application will show an error message
- If you enter an invalid menu option, the application will prompt you again
- All error messages are designed to be clear and actionable