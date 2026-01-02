# Data Model: Advanced Console Todo Application

## Task Entity

**Name**: Task
**Description**: Represents a single todo item with enhanced features

### Fields
- **id**: Integer (unique identifier, auto-generated)
- **title**: String (required, non-empty)
- **description**: String (optional, can be empty)
- **priority**: String (one of "high", "medium", "low", default: "medium")
- **tags**: List of Strings (optional, list of tag strings)
- **due_date**: DateTime (optional, can be None)
- **recurrence_pattern**: String (optional, defines recurrence pattern if recurring task)
- **status**: Boolean (completed or not, default: False)

### Validation Rules
- **id**: Must be unique within the application session, auto-incrementing
- **title**: Required field, must not be empty or contain only whitespace
- **description**: Optional field, can be empty string
- **priority**: Must be one of the allowed values: "high", "medium", "low"
- **tags**: Optional field, list of strings that can be empty
- **due_date**: Optional field, can be None or a valid datetime object
- **recurrence_pattern**: Optional field, can be None or a valid recurrence pattern string
- **status**: Must be a boolean value

### State Transitions
- **From**: False → **To**: True (when user marks task as complete)
- **From**: True → **To**: False (when user marks task as incomplete)
- **Priority**: Can be changed from any value to any other valid value
- **Tags**: Can be added or removed from the list
- **Due Date**: Can be set, updated, or cleared
- **Recurrence**: Can be set, updated, or cleared

## Recurrence Pattern Entity

**Name**: RecurrencePattern
**Description**: Defines how a task repeats over time

### Fields
- **frequency**: String (required, one of "daily", "weekly", "monthly", "yearly", "custom")
- **interval**: Integer (required, how often the pattern repeats, e.g., every 2 weeks)
- **days**: List of Strings (optional, for weekly patterns - e.g., ["monday", "wednesday"])
- **end_condition**: String (optional, defines when recurrence stops - e.g., "never", "after_date", "after_occurrences")
- **end_value**: Mixed (optional, value for end condition - date or number of occurrences)

### Validation Rules
- **frequency**: Must be one of the allowed values: "daily", "weekly", "monthly", "yearly", "custom"
- **interval**: Must be a positive integer
- **days**: If frequency is "weekly", must contain valid day names; otherwise can be empty
- **end_condition**: Must be one of the allowed values: "never", "after_date", "after_occurrences"
- **end_value**: Required if end_condition is "after_date" or "after_occurrences"

## Task Collection

**Name**: TaskList
**Description**: In-memory collection to store all tasks during the application session

### Operations
- **Add**: Add a new task with auto-generated ID, default priority, and "pending" status
- **Get All**: Retrieve all tasks in the collection
- **Get by ID**: Retrieve a specific task by its ID
- **Update**: Modify an existing task's title, description, priority, tags, due_date, recurrence_pattern
- **Delete**: Remove a task by its ID
- **Toggle Status**: Change a task's status between True and False
- **Set Priority**: Change a task's priority level
- **Manage Tags**: Add or remove tags from a task
- **Search**: Find tasks by keyword in title or description
- **Filter**: Find tasks by status, priority, or tags
- **Sort**: Order tasks by priority, alphabetically, or creation time
- **Group by Due Date**: Organize tasks by due date categories (Today, Tomorrow, This Week, Later, Overdue)
- **Generate Recurring Instances**: Create new task instances based on recurrence patterns
- **Check Overdue**: Identify tasks past their due date