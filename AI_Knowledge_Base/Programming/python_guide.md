# Python Guide

## Basics
Python is a readable, dynamically typed language. Blocks are defined by indentation, not braces.

```python
name = "Ada"
numbers = [1, 2, 3]
for n in numbers:
    print(n * 2)
```

## Core types
- **int, float, str, bool:** basic values.
- **list:** ordered and mutable, for example `[1, 2, 3]`.
- **tuple:** ordered and immutable, for example `(1, 2)`.
- **dict:** key-value pairs, for example `{"a": 1}`.
- **set:** unique values with no order.

## Functions
```python
def greet(name: str, excited: bool = False) -> str:
    return f"Hello, {name}" + ("!" if excited else "")
```

## Comprehensions
`squares = [x * x for x in range(10) if x % 2 == 0]` builds a list in one line.

## Files and paths
Use `pathlib.Path` and a `with` block so files close automatically:
```python
from pathlib import Path
text = Path("notes.md").read_text(encoding="utf-8")
```

## Virtual environments
A virtual environment keeps each project's packages separate.
- Create: `python -m venv .venv`
- Activate on Windows: `.venv\Scripts\Activate.ps1`
- Install: `pip install -r requirements.txt`

## Classes
```python
class Dog:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return f"{self.name} says woof"
```
