# Quickstart Guide: Advanced Console Todo Application

## Running the Application

1. Ensure you have Python 3.13+ installed on your system
2. Install required dependencies: `pip install rich python-dateutil`
3. Navigate to the project directory
4. Run the application with the command:
   ```bash
   python src/main.py
   ```

## Using the Application

1. The application will display a beautiful welcome message with an inspiring quote
2. The main menu will show with numbered options and live stats (X Pending | Y Completed)
3. Select an option by entering the corresponding number
4. Follow the prompts to perform the desired action

### Available Options:
- **1. Add Task**: Enter a title (required), description (optional), priority, tags, due date (natural language), and recurrence pattern
- **2. View Task List**: Display all tasks grouped by due date (Today → Tomorrow → Later → Overdue)
- **3. Update Task**: Enter the task ID and provide new details
- **4. Delete Task**: Enter the task ID to remove the task
- **5. Mark as Complete**: Enter the task ID to toggle its completion status
- **6. Set Priority**: Enter the task ID and select priority level (High 🔥, Medium ⚡, Low 🌙)
- **7. Manage Tags**: Enter the task ID and add/remove tags
- **8. Search Tasks**: Enter a keyword to search across titles and descriptions
- **9. Apply Filter**: Filter tasks by status, priority, or tag
- **10. Sort Tasks**: Sort tasks by priority, alphabetically, or creation time
- **11. Set Due Date**: Enter the task ID and specify due date using natural language (e.g., "tomorrow 3pm", "next Monday")
- **12. Set Recurrence**: Enter the task ID and select recurrence pattern (daily, weekly, monthly, custom)
- **13. Smart View**: View tasks in predefined categories (Today, Tomorrow, This Week, Overdue)
- **14. Exit**: Quit the application with an encouraging message

## Example Workflow

1. Start the application (enjoy the beautiful welcome message)
2. Select "1. Add Task" to create a new task with due date and recurrence
3. Enter a title like "Morning workout" and set recurrence to "daily"
4. Select "11. Set Due Date" to set a specific due date using natural language like "tomorrow 6am"
5. Select "13. Smart View" and choose "Today" to see tasks due today
6. Select "2. View Task List" to see all tasks grouped by due date
7. Select "6. Mark as Complete" to mark your completed tasks
8. Select "14. Exit" when finished (receive an encouraging message)

## Natural Language Date Examples

- "tomorrow"
- "next Monday"
- "in 2 days"
- "tomorrow 3pm"
- "Friday at 10:30am"
- "in 2 weeks"
- "next month"

## Recurrence Pattern Examples

- Daily: Repeat every day
- Weekly: Repeat every week
- Monthly: Repeat every month
- Custom: Define your own pattern (e.g., "every weekday", "every 2 weeks")

## Error Handling

- If you enter an invalid task ID, the application will show an error message
- If you enter an invalid menu option, the application will prompt you again
- If you enter an invalid date expression, the application will ask for a valid one
- All error messages are designed to be clear and actionable