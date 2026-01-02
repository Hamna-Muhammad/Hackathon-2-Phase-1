"""
TodoService for the advanced console todo application.

This module contains the enhanced business logic for task management with due dates, recurring tasks, and smart views.
"""

from typing import List, Optional
from datetime import datetime, timedelta
from src.models.task import Task
from src.models.recurrence import RecurrencePattern
from .date_parser import DateParser


class TodoService:
    """
    Service class for managing tasks with in-memory storage and enhanced features.
    
    Attributes:
        _tasks (List[Task]): In-memory list of tasks
        _next_id (int): Counter for generating unique task IDs
        _date_parser (DateParser): Service for parsing natural language dates
    """
    
    def __init__(self):
        """
        Initialize the TodoService with empty task list and ID counter.
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1
        self._date_parser: DateParser = DateParser()
    
    def add_task(self, title: str, description: str = "", priority: str = "medium", tags: List[str] = None, 
                 due_date_str: str = None, recurrence_pattern: str = None) -> Task:
        """
        Add a new task with the given parameters.
        
        Args:
            title (str): Required title of the task
            description (str): Optional description of the task (default: "")
            priority (str): Priority level of the task (default: "medium")
            tags (List[str]): List of tags associated with the task (default: [])
            due_date_str (str): Natural language string for due date (e.g., "tomorrow 3pm", "next Monday")
            recurrence_pattern (str): Recurrence pattern string (e.g., "daily", "weekly", "every monday")
            
        Returns:
            Task: The newly created task with assigned ID and pending status
            
        Raises:
            ValueError: If title is empty or priority is invalid
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        
        if priority not in ["high", "medium", "low"]:
            raise ValueError(f"Invalid priority: {priority}. Must be 'high', 'medium', or 'low'")
        
        if tags is None:
            tags = []
        
        # Parse due date if provided
        due_date = None
        if due_date_str:
            due_date = self._date_parser.parse(due_date_str)
            if due_date is None:
                raise ValueError(f"Could not parse due date: {due_date_str}")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip(),
            priority=priority,
            tags=tags[:] if tags else [],
            due_date=due_date,
            recurring=recurrence_pattern
        )
        self._tasks.append(task)
        self._next_id += 1
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the collection.
        
        Returns:
            List[Task]: List of all tasks
        """
        return self._tasks.copy()
    
    def get_task_by_id(self, task_id: int) -> Task:
        """
        Retrieve a specific task by its ID.
        
        Args:
            task_id (int): ID of the task to retrieve
            
        Returns:
            Task: The task with the specified ID
            
        Raises:
            ValueError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None, 
                   priority: Optional[str] = None, tags: Optional[List[str]] = None) -> Task:
        """
        Update an existing task's details.
        
        Args:
            task_id (int): ID of the task to update
            title (Optional[str]): New title for the task (if provided)
            description (Optional[str]): New description for the task (if provided)
            priority (Optional[str]): New priority for the task (if provided)
            tags (Optional[List[str]]): New tags for the task (if provided)
            
        Returns:
            Task: The updated task
            
        Raises:
            ValueError: If no task with the given ID exists or if priority is invalid
        """
        task = self.get_task_by_id(task_id)
        
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()
        
        if description is not None:
            task.description = description.strip()
        
        if priority is not None:
            if priority not in ["high", "medium", "low"]:
                raise ValueError(f"Invalid priority: {priority}. Must be 'high', 'medium', or 'low'")
            task.priority = priority
        
        if tags is not None:
            task.tags = tags[:]
        
        return task
    
    def delete_task(self, task_id: int) -> None:
        """
        Remove a task by its ID.
        
        Args:
            task_id (int): ID of the task to delete
            
        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        self._tasks.remove(task)
    
    def toggle_completion(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task.
        
        Args:
            task_id (int): ID of the task to toggle
            
        Returns:
            Task: The task with toggled completion status
            
        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.completed = not task.completed
        return task
    
    def set_due_date(self, task_id: int, due_date_str: str) -> Task:
        """
        Set the due date of a task using natural language input.
        
        Args:
            task_id (int): ID of the task to update
            due_date_str (str): Natural language string for due date (e.g., "tomorrow 3pm", "next Monday")
            
        Returns:
            Task: The task with updated due date
            
        Raises:
            ValueError: If no task with the given ID exists or if due date string is invalid
        """
        task = self.get_task_by_id(task_id)
        
        # Parse due date
        due_date = self._date_parser.parse(due_date_str)
        if due_date is None:
            raise ValueError(f"Could not parse due date: {due_date_str}")

        task.due_date = due_date
        return task
    
    def set_recurrence(self, task_id: int, pattern: str) -> Task:
        """
        Set the recurrence pattern of a task.
        
        Args:
            task_id (int): ID of the task to update
            pattern (str): Recurrence pattern string (e.g., "daily", "weekly", "every monday")
            
        Returns:
            Task: The task with updated recurrence pattern
            
        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.recurring = pattern
        return task
    
    def generate_recurring_instances(self) -> None:
        """
        Generate new task instances based on recurrence patterns.
        This method should be called periodically to create new instances of recurring tasks.
        """
        # Find all recurring tasks
        recurring_tasks = [task for task in self._tasks if task.recurring]
        
        for task in recurring_tasks:
            # Check if the task is due to recur based on its pattern
            # For simplicity, we'll implement basic recurrence patterns
            if task.recurring == "daily":
                # Create a new instance for tomorrow
                new_task = Task(
                    id=self._next_id,
                    title=task.title,
                    description=task.description,
                    priority=task.priority,
                    tags=task.tags,
                    due_date=datetime.now() + timedelta(days=1),
                    recurring=task.recurring,
                    completed=False
                )
                self._tasks.append(new_task)
                self._next_id += 1
            elif task.recurring == "weekly":
                # Create a new instance for next week
                new_task = Task(
                    id=self._next_id,
                    title=task.title,
                    description=task.description,
                    priority=task.priority,
                    tags=task.tags,
                    due_date=datetime.now() + timedelta(weeks=1),
                    recurring=task.recurring,
                    completed=False
                )
                self._tasks.append(new_task)
                self._next_id += 1
            # Additional recurrence patterns can be added here
    
    def get_grouped_tasks(self) -> dict:
        """
        Get tasks grouped by due date categories.
        
        Returns:
            dict: Dictionary with keys "overdue", "today", "tomorrow", "this_week", "later", "no_due_date"
        """
        now = datetime.now()
        today = now.date()
        tomorrow = today + timedelta(days=1)
        end_of_week = today + timedelta(days=6)  # Next 6 days
        
        grouped_tasks = {
            "overdue": [],
            "today": [],
            "tomorrow": [],
            "this_week": [],
            "later": [],
            "no_due_date": []
        }
        
        for task in self._tasks:
            if task.due_date is None:
                grouped_tasks["no_due_date"].append(task)
            else:
                due_date = task.due_date.date()
                
                if due_date < today:
                    # Overdue
                    grouped_tasks["overdue"].append(task)
                elif due_date == today:
                    # Today
                    grouped_tasks["today"].append(task)
                elif due_date == tomorrow:
                    # Tomorrow
                    grouped_tasks["tomorrow"].append(task)
                elif today < due_date <= end_of_week:
                    # This week (but not today or tomorrow)
                    grouped_tasks["this_week"].append(task)
                else:
                    # Later
                    grouped_tasks["later"].append(task)
        
        return grouped_tasks
    
    def is_overdue(self, task: Task) -> bool:
        """
        Check if a task is overdue.
        
        Args:
            task (Task): The task to check
            
        Returns:
            bool: True if the task is overdue, False otherwise
        """
        if task.due_date is None:
            return False
        
        now = datetime.now()
        return task.due_date < now and not task.completed