# main.py
from rich import print  # prettier terminal output

def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to Python 🐍"

def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

def list_processing(items):
    """Process a list of items and return a new list."""
    return [item.upper() for item in items]

if __name__ == "__main__":
    # This block runs only when you execute this file directly
    message = greet("World")
    print(f"[bold green]{message}[/bold green]")
    
    items = ["apple", "banana", "cherry"]
    processed_items = list_processing(items)
    print(f"[magenta]Processed items: {processed_items}[/magenta]")
    
    result = add(5, 3)
    print(f"[cyan]5 + 3 = {result}[/cyan]")