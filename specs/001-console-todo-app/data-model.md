# Data Model: Console Todo Application

## Task Entity

**Name**: Task
**Description**: Represents a single todo item

### Fields
- **id**: Integer (unique identifier, auto-generated)
- **title**: String (required, non-empty)
- **description**: String (optional, can be empty)
- **status**: String (either "pending" or "completed", default: "pending")

### Validation Rules
- **id**: Must be unique within the application session, auto-incrementing
- **title**: Required field, must not be empty or contain only whitespace
- **description**: Optional field, can be empty string
- **status**: Must be one of the allowed values: "pending" or "completed"

### State Transitions
- **From**: "pending" → **To**: "completed" (when user marks task as complete)
- **From**: "completed" → **To**: "pending" (when user marks task as incomplete)

## Task Collection

**Name**: TaskList
**Description**: In-memory collection to store all tasks during the application session

### Operations
- **Add**: Add a new task with auto-generated ID and "pending" status
- **Get All**: Retrieve all tasks in the collection
- **Get by ID**: Retrieve a specific task by its ID
- **Update**: Modify an existing task's title and/or description
- **Delete**: Remove a task by its ID
- **Toggle Status**: Change a task's status between "pending" and "completed"