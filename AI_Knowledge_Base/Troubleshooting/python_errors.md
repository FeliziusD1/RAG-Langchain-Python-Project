# Python Errors

## How to read a traceback
Read from the bottom. The last line names the error type and message. The lines above show where it happened, from the oldest call to the newest.

## KeyError
A dictionary key does not exist. Fix: check the spelling, use `d.get("key")` to get `None` instead, or test `"key" in d` first.

## IndexError
A list index is out of range, for example `items[5]` on a list of three items. Fix: check `len(items)` and remember indexes start at 0.

## TypeError
An operation was used on the wrong type, such as `"5" + 3`, or a function was called with the wrong number of arguments. Fix: convert types with `int()` or `str()` and check the function signature.

## ValueError
The type is right but the value is not, for example `int("abc")`. Fix: validate the input or wrap it in `try/except`.

## NameError
A variable is used before it is defined, often because of a typo or a missing import.

## AttributeError
An object has no such attribute, for example calling `.append` on a string, or an object that is unexpectedly `None`.

## ModuleNotFoundError
Python cannot find a package. Fix: install it with `pip install name`, and make sure the correct virtual environment is active.

## IndentationError
Indentation is inconsistent. Use four spaces everywhere and do not mix tabs and spaces.

## FileNotFoundError
The path is wrong. Check the current working directory and prefer `pathlib.Path`.

## RecursionError
A recursive function never reaches its base case, or the recursion is too deep.

## try / except
```python
try:
    value = int(text)
except ValueError:
    value = 0
```
Catch specific errors, not a bare `except`.
