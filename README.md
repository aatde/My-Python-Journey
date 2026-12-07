# My Python Journey 🐍


I'm learning Python step by step to build practical AI solutions. This repository tracks my exercises, the mistakes I ran into, and what I learned from fixing them.


## How to Run

Open a terminal in this repository and run:

```bash
python list_practice.py
```

The script adds a name to the list and prints the last name. The public example also prints the list length.

## Exercises


| File | What it does | Concepts |
| --- | --- | --- |
| [`Hello_World.py`](Hello_World.py) | Prints a greeting | `print()` |
| [`money_checker.py`](money_checker.py) | Reads an amount and responds based on the input | `input()`, `if/else`, nested conditions, `.strip()`, `.lower()` |
| [`age_checker.py`](age_checker.py) | Classifies an age as child, teen, or adult | `if/elif/else`, `and` |
| [`exit_loop.py`](exit_loop.py) | Repeats a prompt until the user types `exit` | `while`, `input()` |
| [`count_to_five.py`](count_to_five.py) | Prints the numbers 1 to 5 | `while`, counters, `<=` |
| [`list_practice.py`](list_practice.py) | Adds a name to a list and prints the last name | Lists, `append()`, `len()`, indexing |


## Lessons Learned


- `input()` returns the user's answer. Assign it to a variable if you need to use it later.
- Indentation determines which lines belong to a block.
- An `if/elif/else` chain runs only the first matching branch. Separate `if` statements can each run.
- A `while` loop can run forever if nothing changes the value its condition depends on.
- `len(names)` returns the number of items. For a non-empty list, `len(names) - 1` is the last index because indexing starts at zero.
- A list index is a position, not the value at that position. I can calculate the index first, then use it to retrieve the item.


## Next


Practice `for` loops on lists, then move on to dictionaries and functions.

