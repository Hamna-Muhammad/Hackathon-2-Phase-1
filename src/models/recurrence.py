"""
Recurrence model for the advanced console todo application.

This module defines the RecurrencePattern data structure for recurring tasks.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class RecurrencePattern:
    """
    Represents a recurrence pattern for recurring tasks.
    
    Attributes:
        frequency (str): How often the task recurs (e.g., "daily", "weekly", "monthly", "yearly")
        interval (int): Interval multiplier for the frequency (e.g., every 2 weeks would be frequency="weekly", interval=2)
        days_of_week (List[str]): Days of the week for weekly recurrences (e.g., ["monday", "wednesday"])
        day_of_month (int): Day of the month for monthly recurrences (e.g., 15 for the 15th of each month)
        end_date (datetime | None): Date when recurrence should end (None means no end date)
        max_occurrences (int | None): Maximum number of occurrences (None means unlimited)
    """
    
    frequency: str  # "daily", "weekly", "monthly", "yearly", "custom"
    interval: int = 1  # e.g., every 2 weeks
    days_of_week: Optional[List[str]] = None  # e.g., ["monday", "wednesday"] for weekly patterns
    day_of_month: Optional[int] = None  # for monthly patterns
    end_date: Optional[datetime] = None  # None means no end date
    max_occurrences: Optional[int] = None  # None means unlimited occurrences

    def __post_init__(self):
        """Initialize mutable default values."""
        if self.days_of_week is None:
            self.days_of_week = []

    def __str__(self) -> str:
        """
        Return a formatted string representation of the recurrence pattern.

        Returns:
            str: Formatted string describing the recurrence pattern
        """
        if self.frequency == "daily":
            if self.interval == 1:
                return "Daily"
            else:
                return f"Every {self.interval} days"
        elif self.frequency == "weekly":
            if self.interval == 1 and len(self.days_of_week) == 0:
                return "Weekly"
            elif self.interval == 1:
                return f"Weekly on {', '.join(self.days_of_week).title()}"
            else:
                return f"Every {self.interval} weeks on {', '.join(self.days_of_week).title()}"
        elif self.frequency == "monthly":
            if self.day_of_month:
                return f"Monthly on day {self.day_of_month}"
            else:
                return f"Every {self.interval} months"
        elif self.frequency == "yearly":
            return f"Yearly"
        else:
            return f"Every {self.interval} {self.frequency}(s)"