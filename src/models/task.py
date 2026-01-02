"""
Task model for the advanced console todo application.

This module defines the enhanced Task data structure with due dates and recurrence.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with enhanced features.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Required title of the task
        description (str): Optional description of the task (default: "")
        priority (str): Priority level of the task (default: "medium")
        tags (list): List of tags associated with the task (default: empty list)
        due_date (datetime | None): Due date of the task (default: None)
        recurring (str | None): Recurrence pattern of the task (default: None)
        completed (bool): Status of the task (default: False)
    """
    
    id: int
    title: str
    description: str = ""
    priority: str = "medium"  # "high", "medium", "low"
    tags: list = None
    due_date: Optional[datetime] = None
    recurring: Optional[str] = None  # e.g., "daily", "weekly", "monthly", "every monday", "every 2 weeks"
    completed: bool = False

    def __post_init__(self):
        """Initialize mutable default values."""
        if self.tags is None:
            self.tags = []

    def __str__(self) -> str:
        """
        Return a formatted string representation of the task with priority emojis, tags, and status.
        
        Returns:
            str: Formatted string with task ID, priority indicator, tags, title, description, due date, recurrence, and status
        """
        # Map priority to emoji
        priority_emojis = {
            "high": "🔥",
            "medium": "⚡", 
            "low": "🌙"
        }
        priority_emoji = priority_emojis.get(self.priority, "⚡")
        
        # Format tags as [tag1][tag2]...
        formatted_tags = "".join([f"[{tag}]" for tag in self.tags]) if self.tags else ""
        
        # Format due date with appropriate indicator
        due_indicator = ""
        if self.due_date:
            now = datetime.now()
            # Compare dates only (ignore time)
            due_only = self.due_date.date()
            today = now.date()
            
            if due_only < today:
                # Overdue
                due_indicator = " ⚠️ Overdue"
            elif due_only == today:
                # Today
                due_indicator = " ⏰ Today"
            elif due_only == today + timedelta(days=1):
                # Tomorrow
                due_indicator = " 📅 Tomorrow"
            else:
                # Future
                due_indicator = f" 🌟 {self.due_date.strftime('%b %d')}"

        # Format recurrence
        recurring_indicator = f" (🔄 {self.recurring})" if self.recurring else ""
        
        # Status emoji
        status_emoji = "✅" if self.completed else "⏳"
        
        return f"{self.id}. {priority_emoji} {self.title} {formatted_tags}{due_indicator}{recurring_indicator} ({status_emoji} {self.description})"