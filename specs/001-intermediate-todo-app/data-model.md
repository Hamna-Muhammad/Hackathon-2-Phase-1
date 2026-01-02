# Data Model: Intermediate Console Todo Application

## Task Entity

**Name**: Task
**Description**: Represents a single todo item with enhanced features

### Fields
- **id**: Integer (unique identifier, auto-generated)
- **title**: String (required, non-empty)
- **description**: String (optional, can be empty)
- **priority**: String (one of "high", "medium", "low", default: "medium")
- **tags**: List of Strings (optional, list of tag strings)
- **status**: Boolean (completed or not, default: False)

### Validation Rules
- **id**: Must be unique within the application session, auto-incrementing
- **title**: Required field, must not be empty or contain only whitespace
- **description**: Optional field, can be empty string
- **priority**: Must be one of the allowed values: "high", "medium", "low"
- **tags**: Optional field, list of strings that can be empty
- **status**: Must be a boolean value

### State Transitions
- **From**: False → **To**: True (when user marks task as complete)
- **From**: True → **To**: False (when user marks task as incomplete)
- **Priority**: Can be changed from any value to any other valid value
- **Tags**: Can be added or removed from the list

## Task Collection

**Name**: TaskList
**Description**: In-memory collection to store all tasks during the application session

### Operations
- **Add**: Add a new task with auto-generated ID, default priority, and "pending" status
- **Get All**: Retrieve all tasks in the collection
- **Get by ID**: Retrieve a specific task by its ID
- **Update**: Modify an existing task's title, description, priority, tags
- **Delete**: Remove a task by its ID
- **Toggle Status**: Change a task's status between True and False
- **Set Priority**: Change a task's priority level
- **Manage Tags**: Add or remove tags from a task
- **Search**: Find tasks by keyword in title or description
- **Filter**: Find tasks by status, priority, or tags
- **Sort**: Order tasks by priority, alphabetically, or creation time