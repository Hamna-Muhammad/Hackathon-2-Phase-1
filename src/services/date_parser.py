"""
Date Parser service for the advanced console todo application.

This module handles natural language date parsing for the todo application.
"""

from datetime import datetime, timedelta
from typing import Optional
import re


class DateParser:
    """
    Service class for parsing natural language date expressions.
    
    This service converts natural language date inputs like "tomorrow", 
    "next Monday", "in 2 days", "tomorrow 3pm" into datetime objects.
    """
    
    def __init__(self):
        """
        Initialize the DateParser with common date expressions.
        """
        # Day names for matching
        self.day_names = {
            'monday': 0, 'tuesday': 1, 'wednesday': 2, 'thursday': 3,
            'friday': 4, 'saturday': 5, 'sunday': 6
        }
        
        # Month names for matching
        self.month_names = {
            'january': 1, 'february': 2, 'march': 3, 'april': 4,
            'may': 5, 'june': 6, 'july': 7, 'august': 8,
            'september': 9, 'october': 10, 'november': 11, 'december': 12
        }

    def parse(self, date_string: str) -> Optional[datetime]:
        """
        Parse a natural language date expression into a datetime object.
        
        Args:
            date_string (str): Natural language date expression (e.g., "tomorrow 3pm", "next Monday")
            
        Returns:
            Optional[datetime]: Parsed datetime object or None if parsing fails
            
        Examples:
            >>> parser = DateParser()
            >>> parser.parse("tomorrow")
            datetime object for tomorrow at 00:00:00
            >>> parser.parse("tomorrow 3pm")
            datetime object for tomorrow at 15:00:00
        """
        if not date_string or not isinstance(date_string, str):
            return None
            
        # Normalize the input
        date_string = date_string.strip().lower()
        if not date_string:
            return None

        # Get base date (today) and time components
        base_date = datetime.now().date()
        hour, minute = 0, 0  # Default to beginning of day

        # Extract time if present (e.g., "3pm", "15:00", "3:30am")
        time_match = re.search(r'(\d{1,2})(?::(\d{2}))?\s*(am|pm)?', date_string)
        if time_match:
            hour = int(time_match.group(1))
            minute = int(time_match.group(2)) if time_match.group(2) else 0
            am_pm = time_match.group(3)
            
            # Handle AM/PM
            if am_pm:
                am_pm = am_pm.lower()
                if am_pm == 'pm' and hour != 12:
                    hour += 12
                elif am_pm == 'am' and hour == 12:
                    hour = 0
                    
            # Remove time part from date string for processing
            time_part = time_match.group(0)
            date_string = date_string.replace(time_part, '').strip()

        # Handle relative dates
        if 'today' in date_string:
            target_date = base_date
        elif 'tomorrow' in date_string:
            target_date = base_date + timedelta(days=1)
        elif 'yesterday' in date_string:
            target_date = base_date - timedelta(days=1)
        elif 'next' in date_string:
            # Handle "next monday", "next week", etc.
            found_day = False
            for day_name, day_num in self.day_names.items():
                if day_name in date_string:
                    # Find the next occurrence of the specified day
                    current_day_num = base_date.weekday()
                    days_ahead = day_num - current_day_num

                    if days_ahead <= 0:  # Target day already happened this week
                        days_ahead += 7

                    target_date = base_date + timedelta(days=days_ahead)
                    found_day = True
                    break

            if not found_day:
                # Handle "next week", "next month"
                if 'week' in date_string:
                    # Next week means 7 days from now
                    target_date = base_date + timedelta(days=7)
                elif 'month' in date_string:
                    # Next month - first day of next month
                    if base_date.month == 12:
                        target_date = base_date.replace(year=base_date.year + 1, month=1, day=1)
                    else:
                        target_date = base_date.replace(month=base_date.month + 1, day=1)
                else:
                    # If we can't parse the date, return None
                    return None
        elif 'in' in date_string:
            # Handle "in 2 days", "in 1 week", etc.
            number_match = re.search(r'in\s+(\d+)\s+(day|week|month|year)s?', date_string)
            if number_match:
                number = int(number_match.group(1))
                unit = number_match.group(2)
                
                if 'day' in unit:
                    target_date = base_date + timedelta(days=number)
                elif 'week' in unit:
                    target_date = base_date + timedelta(weeks=number)
                elif 'month' in unit:
                    # Approximate: add 30 days per month
                    target_date = base_date + timedelta(days=number * 30)
                elif 'year' in unit:
                    target_date = base_date.replace(year=base_date.year + number)
            else:
                # Handle "in 2 days" without explicit unit
                number_match = re.search(r'in\s+(\d+)\s+days?', date_string)
                if number_match:
                    number = int(number_match.group(1))
                    target_date = base_date + timedelta(days=number)
                else:
                    # If we can't parse the date, return None
                    return None
        elif any(day in date_string for day in self.day_names.keys()):
            # Handle "monday", "friday", etc. (this week or next week)
            target_day_name = next(day for day in self.day_names.keys() if day in date_string)
            target_day_num = self.day_names[target_day_name]
            
            current_day_num = base_date.weekday()
            days_ahead = target_day_num - current_day_num
            
            if days_ahead <= 0:  # Target day already happened this week
                days_ahead += 7
                
            target_date = base_date + timedelta(days=days_ahead)
        else:
            # If we can't parse the date, return None
            return None

        # Combine date and time
        return datetime.combine(target_date, datetime.min.time().replace(hour=hour, minute=minute))

    def is_valid_date_expression(self, date_string: str) -> bool:
        """
        Check if a date string is a valid natural language date expression.
        
        Args:
            date_string (str): Date expression to validate
            
        Returns:
            bool: True if the expression can be parsed, False otherwise
        """
        try:
            return self.parse(date_string) is not None
        except:
            return False