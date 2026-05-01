Step 1 — Install Python
First, verify Python is installed:
bashpython --version
# or
python3 --version

Step 2 — Create Your Project Folder

bashmkdir my_python_project
cd my_python_project

Step 3 — Create the Virtual Environment

# Windows
python -m venv venv

# macOS/Linux
python3 -m venv venv

my_python_project/
└── venv/
    ├── bin/         ← (macOS/Linux) Python & pip executables
    ├── Scripts/     ← (Windows) Python & pip executables
    └── lib/         ← Isolated packages live here


Step 4 — Activate the Virtual Environment
bash# Windows (Command Prompt)
venv\Scripts\activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# macOS/Linux
source venv/bin/activate

Your terminal prompt will change to show (venv) — this means it's active:
(venv) user@machine my_python_project $

Learning: Activation modifies your PATH so that python and pip now point to the isolated versions inside venv/, not the global ones.

Step 5 — Create the Project Structure
bash# Create essential files
touch main.py
touch requirements.txt
touch README.md
mkdir src tests
touch src/__init__.py
touch tests/__init__.py
for windows use echo . > main1.py
or type . > main.py
Your structure should look like:
my_python_project/
├── venv/
├── src/
│   └── __init__.py
├── tests/
│   └── __init__.py
├── main.py
├── requirements.txt
└── README.md

 Learning: __init__.py makes a folder a Python package (importable module). requirements.txt lists all dependencies so others can recreate your environment.

Step 6 — Install Packages
bash
pip install requests rich

Learning: pip install downloads packages from PyPI (Python Package Index) into your active virtual environment only — not globally.

Step 7 — Freeze Your Dependencies
pip freeze > requirements.txt
This saves all installed packages and their exact versions into requirements.txt:
requests==2.31.0
rich==13.7.0

Learning: Anyone cloning your project can run pip install -r requirements.txt to get the exact same packages. This is how teams share reproducible environments.

 

Step 8 — Write Your First Python Code
Open main.py and write:

python
# main.py
from rich import print  # prettier terminal output

def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to Python 🐍"

def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

if __name__ == "__main__":
    # This block runs only when you execute this file directly
    message = greet("World")
    print(f"[bold green]{message}[/bold green]")
    
    result = add(5, 3)
    print(f"[cyan]5 + 3 = {result}[/cyan]")
📖 Learning concepts here:

def — defines a function
type hints (str, int) — document what types a function expects/returns
"""docstrings""" — documentation for functions
if __name__ == "__main__" — this is Python's entry point guard; code here only runs when the file is executed directly, not when imported
Step 9 — Run Your Code
bash
python main.py
Step 10 — Write a Basic Test
Open tests/test_main.py:

python
# tests/test_main.py
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import greet, add

def test_greet():
    assert greet("Alice") == "Hello, Alice! Welcome to Python 🐍"

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
Install and run pytest:

bash
pip install pytest
pytest tests/
📖 Learning: assert checks if a condition is True — if not, the test fails. Testing is a core habit in professional Python development.

Step 11 — Deactivate When Done
bash
deactivate
Your prompt returns to normal. The virtual environment still exists — just reactivate it next time with source venv/bin/activate.

Step 12 — Add a .gitignore
If using Git, never commit your venv/ folder:

bash
# .gitignore
venv/
__pycache__/
*.pyc
.env
📖 Learning: venv/ can be hundreds of MB and is machine-specific. Always recreate it from requirements.txt instead.

🗺️ Summary Cheatsheet
Command	Purpose
python3 -m venv venv	Create virtual environment
source venv/bin/activate	Activate it
pip install <package>	Install a package (isolated)
pip freeze > requirements.txt	Save dependencies
pip install -r requirements.txt	Restore dependencies
deactivate	Exit virtual environment
🚀 What to Learn Next
Once comfortable with this setup, explore these Python basics in order:

Data types — strings, lists, dicts, tuples, sets
Control flow — if/else, for loops, while loops
Functions — args, kwargs, return values
File I/O — reading/writing files
Error handling — try/except blocks
OOP — classes and objects
Modules — splitting code across files
Each of these can be practiced as small scripts inside your src/ folder within this exact project setup! 🎯

