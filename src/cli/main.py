"""
Ultimate Intelligent Console Interface for the advanced console todo application.

This module implements the interactive menu application with stunning visuals and emotional engagement.
"""

import sys
import os
from typing import Optional

# Add the parent directory to the path so we can import from src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

try:
    from rich.console import Console
    from rich.table import Table
    from rich.text import Text
    from rich.prompt import Prompt
    from rich.panel import Panel
    from rich import print as rprint
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    # Fallback to standard print
    print("Rich library not available, using standard print")
    rprint = print

from src.services.todo_service import TodoService


class TodoCLI:
    """
    Command-line interface for the enhanced todo application with premium visual experience.
    
    Attributes:
        service (TodoService): The service instance for task management
        console (Console): Rich console instance for enhanced output (if available)
    """
    
    def __init__(self):
        """
        Initialize the CLI with a TodoService instance and rich console.
        """
        self.service = TodoService()
        if RICH_AVAILABLE:
            self.console = Console()
        else:
            self.console = None
    
    def display_header(self) -> None:
        """
        Display the premium app header with style.
        """
        if RICH_AVAILABLE:
            rprint(Panel("[bold magenta]✨ TodoMaster Pro v2.0 ✨[/bold magenta]", expand=False))
        else:
            print("✨ TodoMaster Pro v2.0 ✨")
    
    def display_menu(self) -> None:
        """
        Display the enhanced main menu with all available options.
        """
        self.display_header()
        if RICH_AVAILABLE:
            rprint("\n[bright_yellow]📋 Main Menu:[/bright_yellow]")
            rprint("1. 📌 Add Task")
            rprint("2. 📋 View Task List")
            rprint("3. ✏️  Update Task")
            rprint("4. 🗑️  Delete Task")
            rprint("5. ✅ Mark as Complete")
            rprint("6. 🔥 Set Priority")
            rprint("7. 🏷️  Manage Tags")
            rprint("8. 🔍 Search Tasks")
            rprint("9. 🎯 Apply Filters")
            rprint("10. 🔃 Sort Tasks")
            rprint("11. 📅 Set Due Date & Recurring")
            rprint("12. 🚪 Exit")
        else:
            print("\n📋 Main Menu:")
            print("1. 📌 Add Task")
            print("2. 📋 View Task List")
            print("3. ✏️  Update Task")
            print("4. 🗑️  Delete Task")
            print("5. ✅ Mark as Complete")
            print("6. 🔥 Set Priority")
            print("7. 🏷️  Manage Tags")
            print("8. 🔍 Search Tasks")
            print("9. 🎯 Apply Filters")
            print("10. 🔃 Sort Tasks")
            print("11. 📅 Set Due Date & Recurring")
            print("12. 🚪 Exit")

        # Show live stats
        all_tasks = self.service.get_all_tasks()
        pending_tasks = [task for task in all_tasks if not task.completed]
        completed_tasks = [task for task in all_tasks if task.completed]

        if RICH_AVAILABLE:
            rprint(f"\n📊 Live Stats: [cyan]{len(pending_tasks)} Pending[/cyan] | [green]{len(completed_tasks)} Completed[/green]")
        else:
            print(f"\n📊 Live Stats: {len(pending_tasks)} Pending | {len(completed_tasks)} Completed")
        print("-" * 30 if not RICH_AVAILABLE else "")
    
    def get_user_choice(self) -> int:
        """
        Get and validate user's menu choice.
        
        Returns:
            int: Valid menu choice (1-12)
        """
        while True:
            try:
                choice_str = input("Enter your choice (1-12): ").strip()
                choice = int(choice_str)
                if 1 <= choice <= 12:
                    return choice
                else:
                    if RICH_AVAILABLE:
                        rprint("[red]❌ Invalid choice. Please enter a number between 1 and 12.[/red]")
                    else:
                        print("❌ Invalid choice. Please enter a number between 1 and 12.")
            except ValueError:
                if RICH_AVAILABLE:
                    rprint("[red]❌ Invalid input. Please enter a number.[/red]")
                else:
                    print("❌ Invalid input. Please enter a number.")
    
    def add_task(self) -> None:
        """
        Handle adding a new task with priority and tags.
        """
        try:
            title = input("Enter task title: ").strip()
            if not title:
                if RICH_AVAILABLE:
                    rprint("[red]❌ Task title cannot be empty.[/red]")
                else:
                    print("❌ Task title cannot be empty.")
                return
            
            description = input("Enter task description (optional): ").strip()
            
            # Get priority
            if RICH_AVAILABLE:
                rprint("\nSelect priority level:")
                rprint("1. 🔥 High")
                rprint("2. ⚡ Medium (default)")
                rprint("3. 🌙 Low")
            else:
                print("\nSelect priority level:")
                print("1. 🔥 High")
                print("2. ⚡ Medium (default)")
                print("3. 🌙 Low")
            
            priority_choice = input("Enter priority (1-3, default 2): ").strip()
            priority_map = {"1": "high", "2": "medium", "3": "low"}
            priority = priority_map.get(priority_choice, "medium")
            
            # Get tags
            tags_input = input("Enter tags separated by commas (optional, e.g., work,home): ").strip()
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
            
            # Get due date
            due_date_input = input("Enter due date (optional, natural language like 'tomorrow', 'next Monday'): ").strip()
            
            # Get recurrence
            recurrence_input = input("Enter recurrence pattern (optional, e.g., daily, weekly, monthly): ").strip()
            
            task = self.service.add_task(title, description, priority, tags, due_date_input, recurrence_input)
            if RICH_AVAILABLE:
                rprint(f"[bold green]✅ Task added successfully![/bold green] ID: {task.id}")
            else:
                print(f"✅ Task added successfully! ID: {task.id}")
        except ValueError as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Error: {e}[/red]")
            else:
                print(f"❌ Error: {e}")
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Unexpected error: {e}[/red]")
            else:
                print(f"❌ Unexpected error: {e}")
    
    def view_tasks(self) -> None:
        """
        Handle viewing all tasks in a stunning table format.
        """
        try:
            tasks = self.service.get_all_tasks()
            if not tasks:
                if RICH_AVAILABLE:
                    rprint(Panel("[bold cyan]🎉 You're all caught up! Time for a break? ☕[/bold cyan]", expand=False))
                else:
                    print("🎉 You're all caught up! Time for a break? ☕")
                return
            
            if RICH_AVAILABLE:
                # Group tasks by due date
                grouped_tasks = self.service.get_grouped_tasks()

                # Display each group
                for category, tasks_in_category in grouped_tasks.items():
                    if tasks_in_category:
                        # Create a table for this category
                        table = Table(title=f"[bold]{category.replace('_', ' ').title()}[/bold]", show_header=True, header_style="bold magenta")
                        table.add_column("ID", style="dim", width=5)
                        table.add_column("Priority", min_width=10)
                        table.add_column("Title", min_width=15)
                        table.add_column("Tags", min_width=15)
                        table.add_column("Description", min_width=20)
                        table.add_column("Due Date", min_width=12)
                        table.add_column("Status", min_width=10)

                        for task in tasks_in_category:
                            # Map priority to emoji and color
                            priority_emojis = {
                                "high": "[red]🔥 High[/red]",
                                "medium": "[yellow]⚡ Medium[/yellow]",
                                "low": "[blue]🌙 Low[/blue]"
                            }
                            priority_display = priority_emojis.get(task.priority, "⚡ Medium")

                            # Format tags as colored badges
                            formatted_tags = " ".join([f"[green][{tag}][/green]" for tag in task.tags]) if task.tags else "None"

                            # Format due date
                            due_date_str = "None"
                            if task.due_date:
                                due_date_str = task.due_date.strftime("%b %d")

                            # Status with emoji
                            status = "[green]✅ Completed[/green]" if task.completed else "[yellow]⏳ Pending[/yellow]"

                            table.add_row(
                                str(task.id),
                                priority_display,
                                task.title,
                                formatted_tags,
                                task.description,
                                due_date_str,
                                status
                            )

                        self.console.print(table)
            else:
                # Fallback to basic table format
                print("\nTask List:")
                print(f"{'ID':<4} {'Priority':<10} {'Title':<20} {'Tags':<20} {'Description':<30} {'Due Date':<12} {'Status':<10}")
                print("-" * 110)
                
                for task in tasks:
                    priority_emojis = {
                        "high": "🔥 High",
                        "medium": "⚡ Medium",
                        "low": "🌙 Low"
                    }
                    priority_display = priority_emojis.get(task.priority, "⚡ Medium")
                    
                    tags_str = " ".join([f"[{tag}]" for tag in task.tags]) if task.tags else "None"
                    
                    due_date_str = "None"
                    if task.due_date:
                        due_date_str = task.due_date.strftime("%b %d")
                    
                    status = "✅ Completed" if task.completed else "⏳ Pending"
                    
                    print(f"{task.id:<4} {priority_display:<10} {task.title[:18]:<20} {tags_str[:18]:<20} {task.description[:28]:<30} {due_date_str:<12} {status:<10}")
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Error viewing tasks: {e}[/red]")
            else:
                print(f"❌ Error viewing tasks: {e}")
    
    def update_task(self) -> None:
        """
        Handle updating a task.
        """
        try:
            task_id = self.get_task_id("update")
            if task_id is None:
                return
            
            # Get the current task to show current values
            current_task = self.service.get_task_by_id(task_id)
            if RICH_AVAILABLE:
                rprint(f"[cyan]Current title:[/cyan] {current_task.title}")
                rprint(f"[cyan]Current description:[/cyan] {current_task.description}")
                rprint(f"[cyan]Current priority:[/cyan] {current_task.priority}")
                rprint(f"[cyan]Current tags:[/cyan] {', '.join(current_task.tags) if current_task.tags else 'None'}")
            else:
                print(f"Current title: {current_task.title}")
                print(f"Current description: {current_task.description}")
                print(f"Current priority: {current_task.priority}")
                print(f"Current tags: {', '.join(current_task.tags) if current_task.tags else 'None'}")
            
            new_title = input("Enter new title (or press Enter to keep current): ").strip()
            new_description = input("Enter new description (or press Enter to keep current): ").strip()
            
            # Get new priority if needed
            if RICH_AVAILABLE:
                rprint("Select new priority (leave blank to keep current):")
                rprint("1. 🔥 High")
                rprint("2. ⚡ Medium")
                rprint("3. 🌙 Low")
            else:
                print("Select new priority (leave blank to keep current):")
                print("1. 🔥 High")
                print("2. ⚡ Medium")
                print("3. 🌙 Low")
            
            priority_choice = input("Enter priority (1-3, or press Enter to skip): ").strip()
            new_priority = None
            if priority_choice in ["1", "2", "3"]:
                priority_map = {"1": "high", "2": "medium", "3": "low"}
                new_priority = priority_map[priority_choice]
            elif priority_choice:
                if RICH_AVAILABLE:
                    rprint("[red]❌ Invalid priority choice.[/red]")
                else:
                    print("❌ Invalid priority choice.")
                return
            
            # Get new tags if needed
            tags_input = input("Enter new tags separated by commas (or press Enter to keep current): ").strip()
            new_tags = None
            if tags_input:
                new_tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
            
            # Prepare update parameters
            title_update = new_title if new_title else None
            description_update = new_description if new_description else None
            priority_update = new_priority if new_priority else None
            tags_update = new_tags if new_tags else None
            
            # Perform updates
            updated_task = self.service.update_task(task_id, title_update, description_update, priority_update, tags_update)
            if RICH_AVAILABLE:
                rprint(f"[bold green]✅ Task {task_id} updated successfully![/bold green]")
            else:
                print(f"✅ Task {task_id} updated successfully.")
        except ValueError as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Error: {e}[/red]")
            else:
                print(f"❌ Error: {e}")
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Unexpected error: {e}[/red]")
            else:
                print(f"❌ Unexpected error: {e}")
    
    def delete_task(self) -> None:
        """
        Handle deleting a task.
        """
        try:
            task_id = self.get_task_id("delete")
            if task_id is None:
                return
            
            self.service.delete_task(task_id)
            if RICH_AVAILABLE:
                rprint(f"[bold green]✅ Task {task_id} deleted successfully.[/bold green]")
            else:
                print(f"✅ Task {task_id} deleted successfully.")
        except ValueError as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Error: {e}[/red]")
            else:
                print(f"❌ Error: {e}")
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Unexpected error: {e}[/red]")
            else:
                print(f"❌ Unexpected error: {e}")
    
    def toggle_completion(self) -> None:
        """
        Handle toggling task completion status.
        """
        try:
            task_id = self.get_task_id("toggle completion for")
            if task_id is None:
                return
            
            task = self.service.toggle_completion(task_id)
            status = "completed" if task.completed else "pending"
            if RICH_AVAILABLE:
                rprint(f"[bold green]✅ Task {task_id} marked as {status}.[/bold green]")
            else:
                print(f"✅ Task {task_id} marked as {status}.")
        except ValueError as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Error: {e}[/red]")
            else:
                print(f"❌ Error: {e}")
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Unexpected error: {e}[/red]")
            else:
                print(f"❌ Unexpected error: {e}")
    
    def set_priority(self) -> None:
        """
        Handle setting task priority.
        """
        try:
            task_id = self.get_task_id("set priority for")
            if task_id is None:
                return
            
            if RICH_AVAILABLE:
                rprint("Select priority level:")
                rprint("1. 🔥 High")
                rprint("2. ⚡ Medium")
                rprint("3. 🌙 Low")
            else:
                print("Select priority level:")
                print("1. 🔥 High")
                print("2. ⚡ Medium")
                print("3. 🌙 Low")
            
            priority_choice = input("Enter priority (1-3): ").strip()
            priority_map = {"1": "high", "2": "medium", "3": "low"}
            
            if priority_choice not in priority_map:
                if RICH_AVAILABLE:
                    rprint("[red]❌ Invalid priority choice.[/red]")
                else:
                    print("❌ Invalid priority choice.")
                return
            
            # Update the task by getting it and changing its priority directly
            task = self.service.get_task_by_id(task_id)
            task.priority = priority_map[priority_choice]
            
            if RICH_AVAILABLE:
                rprint(f"[bold green]✅ Task {task_id} priority set to {priority_map[priority_choice]}.[/bold green]")
            else:
                print(f"✅ Task {task_id} priority set to {priority_map[priority_choice]}.")
        except ValueError as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Error: {e}[/red]")
            else:
                print(f"❌ Error: {e}")
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Unexpected error: {e}[/red]")
            else:
                print(f"❌ Unexpected error: {e}")
    
    def manage_tags(self) -> None:
        """
        Handle managing task tags.
        """
        try:
            task_id = self.get_task_id("manage tags for")
            if task_id is None:
                return
            
            if RICH_AVAILABLE:
                rprint("Choose an option:")
                rprint("1. Add tags")
                rprint("2. Remove tags")
                rprint("3. Replace all tags")
            else:
                print("Choose an option:")
                print("1. Add tags")
                print("2. Remove tags")
                print("3. Replace all tags")
            
            choice = input("Enter choice (1-3): ").strip()
            
            if choice == "1":
                # Add tags
                tags_input = input("Enter tags to add (comma-separated): ").strip()
                if not tags_input:
                    if RICH_AVAILABLE:
                        rprint("[red]❌ No tags provided.[/red]")
                    else:
                        print("❌ No tags provided.")
                    return
                
                tags_to_add = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
                current_task = self.service.get_task_by_id(task_id)
                
                for tag in tags_to_add:
                    if tag not in current_task.tags:
                        current_task.tags.append(tag)
                
                if RICH_AVAILABLE:
                    rprint(f"[bold green]✅ Tags added to task {task_id}. Current tags: {', '.join(current_task.tags)}[/bold green]")
                else:
                    print(f"✅ Tags added to task {task_id}. Current tags: {', '.join(current_task.tags)}")
                
            elif choice == "2":
                # Remove tags
                tags_input = input("Enter tags to remove (comma-separated): ").strip()
                if not tags_input:
                    if RICH_AVAILABLE:
                        rprint("[red]❌ No tags provided.[/red]")
                    else:
                        print("❌ No tags provided.")
                    return
                
                tags_to_remove = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
                current_task = self.service.get_task_by_id(task_id)
                
                for tag in tags_to_remove:
                    if tag in current_task.tags:
                        current_task.tags.remove(tag)
                
                if RICH_AVAILABLE:
                    rprint(f"[bold green]✅ Tags removed from task {task_id}. Current tags: {', '.join(current_task.tags)}[/bold green]")
                else:
                    print(f"✅ Tags removed from task {task_id}. Current tags: {', '.join(current_task.tags)}")
                
            elif choice == "3":
                # Replace all tags
                tags_input = input("Enter new tags (comma-separated): ").strip()
                new_tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else []
                
                current_task = self.service.get_task_by_id(task_id)
                current_task.tags = new_tags
                
                if RICH_AVAILABLE:
                    rprint(f"[bold green]✅ Tags replaced for task {task_id}. New tags: {', '.join(current_task.tags)}[/bold green]")
                else:
                    print(f"✅ Tags replaced for task {task_id}. New tags: {', '.join(current_task.tags)}")
            else:
                if RICH_AVAILABLE:
                    rprint("[red]❌ Invalid choice.[/red]")
                else:
                    print("❌ Invalid choice.")
        except ValueError as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Error: {e}[/red]")
            else:
                print(f"❌ Error: {e}")
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Unexpected error: {e}[/red]")
            else:
                print(f"❌ Unexpected error: {e}")
    
    def search_tasks(self) -> None:
        """
        Handle searching tasks.
        """
        if RICH_AVAILABLE:
            rprint("[yellow]🔍 Search feature not yet implemented in this version.[/yellow]")
        else:
            print("🔍 Search feature not yet implemented in this version.")
    
    def apply_filters(self) -> None:
        """
        Handle applying filters to tasks.
        """
        if RICH_AVAILABLE:
            rprint("[yellow]🎯 Filter feature not yet implemented in this version.[/yellow]")
        else:
            print("🎯 Filter feature not yet implemented in this version.")
    
    def sort_tasks(self) -> None:
        """
        Handle sorting tasks.
        """
        if RICH_AVAILABLE:
            rprint("[yellow]🔃 Sort feature not yet implemented in this version.[/yellow]")
        else:
            print("🔃 Sort feature not yet implemented in this version.")
    
    def set_due_date_and_recurring(self) -> None:
        """
        Handle setting due date and recurring pattern for a task.
        """
        try:
            task_id = self.get_task_id("set due date and recurring for")
            if task_id is None:
                return
            
            # Get due date
            due_date_input = input("Enter due date (natural language like 'tomorrow', 'next Monday'): ").strip()
            if due_date_input:
                task = self.service.set_due_date(task_id, due_date_input)
                if RICH_AVAILABLE:
                    rprint(f"[bold green]✅ Due date set for task {task_id}.[/bold green]")
                else:
                    print(f"✅ Due date set for task {task_id}.")

            # Get recurrence pattern
            recurrence_input = input("Enter recurrence pattern (e.g., daily, weekly, monthly): ").strip()
            if recurrence_input:
                task = self.service.set_recurrence(task_id, recurrence_input)
                if RICH_AVAILABLE:
                    rprint(f"[bold green]✅ Recurrence pattern set for task {task_id}.[/bold green]")
                else:
                    print(f"✅ Recurrence pattern set for task {task_id}.")
        except ValueError as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Error: {e}[/red]")
            else:
                print(f"❌ Error: {e}")
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Unexpected error: {e}[/red]")
            else:
                print(f"❌ Unexpected error: {e}")
    
    def get_task_id(self, action: str) -> Optional[int]:
        """
        Get and validate a task ID from user input.
        
        Args:
            action (str): The action being performed (for error message)
            
        Returns:
            Optional[int]: Valid task ID or None if invalid
        """
        try:
            task_id = int(input(f"Enter task ID to {action}: "))
            # Verify the task exists
            self.service.get_task_by_id(task_id)
            return task_id
        except ValueError as e:
            if "not found" in str(e):
                if RICH_AVAILABLE:
                    rprint(f"[red]❌ Error: Task with ID {task_id} does not exist.[/red]")
                else:
                    print(f"❌ Error: Task with ID {task_id} does not exist.")
            else:
                if RICH_AVAILABLE:
                    rprint(f"[red]❌ Invalid task ID: {e}[/red]")
                else:
                    print(f"❌ Invalid task ID: {e}")
            return None
        except Exception as e:
            if RICH_AVAILABLE:
                rprint(f"[red]❌ Unexpected error: {e}[/red]")
            else:
                print(f"❌ Unexpected error: {e}")
            return None
    
    def run(self) -> None:
        """
        Run the main application loop.
        """
        if RICH_AVAILABLE:
            rprint(Panel("[bold blue]Welcome to TodoMaster Pro! Your tasks await...[/bold blue]", expand=False))
        else:
            print("Welcome to TodoMaster Pro! Your tasks await...")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.view_tasks()
            elif choice == 3:
                self.update_task()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                self.toggle_completion()
            elif choice == 6:
                self.set_priority()
            elif choice == 7:
                self.manage_tags()
            elif choice == 8:
                self.search_tasks()
            elif choice == 9:
                self.apply_filters()
            elif choice == 10:
                self.sort_tasks()
            elif choice == 11:
                self.set_due_date_and_recurring()
            elif choice == 12:
                if RICH_AVAILABLE:
                    rprint(Panel("[bold green]Thank you for using TodoMaster Pro. Stay productive! 👋[/bold green]", expand=False))
                else:
                    print("Thank you for using TodoMaster Pro. Stay productive! 👋")
                break
            
            # Pause to let user see the result before showing menu again
            input("\nPress Enter to continue...")


def main():
    """
    Main entry point for the application.
    """
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()