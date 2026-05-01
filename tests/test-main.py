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