# 🐍 Week 1–2: Python Core Foundations
### Top 1% Backend Developer Roadmap — Phase 1

> **Philosophy:** Build before you learn. Every section ends with hands-on exercises — not passive reading.
> Stop memorizing. Start building.

---

## 📋 Table of Contents

1. [Overview & Goals](#1-overview--goals)
2. [Setup Your Environment](#2-setup-your-environment)
3. [Variables & Data Types](#3-variables--data-types)
4. [Operators & Expressions](#4-operators--expressions)
5. [Control Flow](#5-control-flow)
6. [Functions](#6-functions)
7. [Data Structures](#7-data-structures)
8. [Error Handling](#8-error-handling)
9. [File I/O](#9-file-io)
10. [Modules & Packages](#10-modules--packages)
11. [How the Internet Works (Parallel Track)](#11-how-the-internet-works-parallel-track)
12. [Mini Projects](#12-mini-projects)
13. [Week 1–2 Checklist](#13-week-12-checklist)

---

## 1. Overview & Goals

### What You Will Build This Week

By the end of Week 1–2, you will have built:

- A **command-line task manager** (using variables, functions, file I/O, error handling)
- A **file log analyzer** (reading files, parsing data, writing output)
- Made your first **real HTTP request** via Postman and read the response headers

### What to SKIP (don't waste time on):

| ❌ SKIP | ✅ DO INSTEAD |
|---------|-------------|
| Watching 10-hour Python "full course" videos | Write code for 1 hour, read docs for 30 min |
| Memorizing all built-in functions | Learn by searching when you need them |
| Learning Python AND JavaScript at the same time | Go deep on Python only |
| Any web framework (Django, FastAPI) | Understand raw Python first |

### Time Budget (2 weeks)

| Topic | Time |
|-------|------|
| Variables, Types, Operators | 2 hours |
| Control Flow | 2 hours |
| Functions (deep dive) | 4 hours |
| Data Structures | 3 hours |
| Error Handling | 3 hours |
| File I/O | 3 hours |
| Modules & Packages | 2 hours |
| Internet fundamentals (parallel) | 3 hours |
| Mini Projects | 8 hours |
| **Total** | **~30 hours** |

---

## 2. Setup Your Environment

### Install Python (3.11+)

```bash
# Check if Python is already installed
python3 --version

# Ubuntu/Debian
sudo apt update && sudo apt install python3 python3-pip python3-venv -y

# Verify
python3 --version   # should be 3.11+
pip3 --version
```

### Create a Virtual Environment (always do this!)

```bash
# Create project folder
mkdir ~/python-week1 && cd ~/python-week1

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate       # Linux/Mac
# venv\Scripts\activate        # Windows

# Your prompt will show (venv) when activated
# Install nothing yet — we use the standard library this week
```

### Your Editor

Use **VS Code** with the Python extension, or any editor you prefer.

```bash
# Run a Python file
python3 script.py

# Run Python interactively (REPL — use this to experiment!)
python3
>>> print("Hello, World!")
Hello, World!
>>> exit()
```

> 💡 **Tip:** Use the REPL constantly to test small snippets. It's your lab.

---

## 3. Variables & Data Types

### 3.1 Variables

Python is **dynamically typed** — no need to declare types.

```python
# Variables — just assign them
name = "Alice"
age = 25
height = 1.75
is_active = True
nothing = None

# Python infers the type
print(type(name))     # <class 'str'>
print(type(age))      # <class 'int'>
print(type(height))   # <class 'float'>
print(type(is_active))# <class 'bool'>
print(type(nothing))  # <class 'NoneType'>
```

### 3.2 Core Data Types

#### Strings

```python
# Creating strings
greeting = "Hello, World!"
multiline = """
This is a
multiline string.
"""

# Common string operations
name = "python"
print(name.upper())          # PYTHON
print(name.capitalize())     # Python
print(name.replace("p", "P"))# Python
print(len(name))             # 6
print(name[0])               # p   (indexing)
print(name[1:4])             # yth (slicing)
print(name[-1])              # n   (negative index)

# f-strings (use these — they're the modern way)
user = "Alice"
score = 98.5
print(f"User {user} scored {score:.1f}%")  # User Alice scored 98.5%

# String methods you'll use daily
sentence = "  hello world  "
print(sentence.strip())           # "hello world"
print(sentence.split())           # ['hello', 'world']
print(",".join(["a", "b", "c"])) # "a,b,c"
print("hello".startswith("hel")) # True
print("world" in sentence)       # True
```

#### Numbers

```python
# Integer
x = 10
y = 3

print(x + y)   # 13  — addition
print(x - y)   # 7   — subtraction
print(x * y)   # 30  — multiplication
print(x / y)   # 3.333... — true division (always float)
print(x // y)  # 3   — floor division (integer result)
print(x % y)   # 1   — modulo (remainder)
print(x ** y)  # 1000 — exponentiation

# Float
pi = 3.14159
print(round(pi, 2))   # 3.14
print(int(pi))        # 3  (truncates, doesn't round)
print(abs(-42))       # 42

# Useful: check type
print(isinstance(42, int))    # True
print(isinstance(3.14, float))# True
```

#### Booleans

```python
# Booleans
is_logged_in = True
is_admin = False

# Truthy and Falsy values — critical to understand
# Falsy: False, None, 0, 0.0, "", [], {}, set()
# Truthy: everything else

print(bool(0))      # False
print(bool(""))     # False
print(bool([]))     # False
print(bool(None))   # False
print(bool(1))      # True
print(bool("hi"))   # True
print(bool([1,2]))  # True

# Practical use
username = ""
if not username:
    print("Username is required")  # This runs because "" is falsy
```

### 3.3 Type Conversion

```python
# Converting between types
num_str = "42"
num = int(num_str)         # str -> int
price_str = "19.99"
price = float(price_str)   # str -> float
code = str(200)            # int -> str

# Be careful — this can fail!
# int("hello")  # ValueError: invalid literal for int()

# Safe conversion with error handling (covered in section 8)
def safe_int(value, default=0):
    try:
        return int(value)
    except (ValueError, TypeError):
        return default

print(safe_int("42"))     # 42
print(safe_int("hello"))  # 0
print(safe_int(None))     # 0
```

---

## 4. Operators & Expressions

### 4.1 Comparison Operators

```python
a, b = 10, 20

print(a == b)   # False — equal
print(a != b)   # True  — not equal
print(a < b)    # True  — less than
print(a > b)    # False — greater than
print(a <= b)   # True  — less than or equal
print(a >= b)   # False — greater than or equal

# Identity vs Equality — important!
x = [1, 2, 3]
y = [1, 2, 3]
z = x

print(x == y)   # True  — same VALUE
print(x is y)   # False — different OBJECT in memory
print(x is z)   # True  — same OBJECT (z points to x)

# Use == for value comparison, is only for None checks
result = None
if result is None:          # ✅ correct
    print("No result yet")
if result == None:          # ⚠️ works, but bad practice
    print("No result yet")
```

### 4.2 Logical Operators

```python
age = 20
has_id = True

# and, or, not
print(age >= 18 and has_id)    # True  — both must be True
print(age >= 18 or has_id)     # True  — at least one True
print(not has_id)              # False — inverts

# Short-circuit evaluation
# 'and' stops at first False, 'or' stops at first True
def expensive_check():
    print("checking...")
    return True

False and expensive_check()    # expensive_check() never runs!
True or expensive_check()      # expensive_check() never runs!

# Practical pattern — default values
user_input = ""
username = user_input or "Guest"   # "Guest" because "" is falsy
print(username)  # Guest
```

### 4.3 Assignment Operators

```python
count = 0
count += 1    # count = count + 1 → 1
count -= 1    # count = count - 1 → 0
count *= 5    # count = count * 5 → 0
count = 10
count //= 3   # count = count // 3 → 3
count **= 2   # count = count ** 2 → 9
```

---

## 5. Control Flow

### 5.1 if / elif / else

```python
def classify_score(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

print(classify_score(95))   # A
print(classify_score(72))   # C
print(classify_score(50))   # F

# Ternary (one-liner if/else)
age = 20
status = "adult" if age >= 18 else "minor"
print(status)   # adult
```

### 5.2 Loops

#### for loop

```python
# Iterate over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Range — generate numbers
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):       # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):   # 0, 2, 4, 6, 8 (step=2)
    print(i)

# enumerate — get index AND value (use this, not range(len(...)))
names = ["Alice", "Bob", "Charlie"]
for index, name in enumerate(names):
    print(f"{index}: {name}")
# 0: Alice
# 1: Bob
# 2: Charlie

# zip — iterate multiple lists together
scores = [95, 80, 72]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
# Alice: 95
# Bob: 80
# Charlie: 72
```

#### while loop

```python
# while — when you don't know how many iterations
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    password = input("Enter password: ")
    if password == "secret":
        print("Access granted!")
        break
    attempts += 1
    print(f"Wrong! {max_attempts - attempts} attempts left.")
else:
    # The else block runs if the loop completes WITHOUT a break
    print("Too many failed attempts. Account locked.")
```

#### Loop control

```python
# break — exit the loop immediately
# continue — skip to the next iteration

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Print only odd numbers
for n in numbers:
    if n % 2 == 0:
        continue    # skip even numbers
    print(n)        # 1, 3, 5, 7, 9

# Find first number > 5
for n in numbers:
    if n > 5:
        print(f"Found: {n}")  # Found: 6
        break
```

### 5.3 List Comprehensions

```python
# Traditional way
squares = []
for i in range(10):
    squares.append(i ** 2)

# List comprehension — more Pythonic
squares = [i ** 2 for i in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With condition
even_squares = [i ** 2 for i in range(10) if i % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]

# Practical example: clean a list of strings
raw_names = ["  Alice ", "BOB", "charlie  ", ""]
clean_names = [name.strip().title() for name in raw_names if name.strip()]
print(clean_names)  # ['Alice', 'Bob', 'Charlie']
```

---

## 6. Functions

> Functions are the most important concept in this week. Master them.

### 6.1 Defining Functions

```python
# Basic function
def greet(name):
    """Return a greeting message for name."""
    return f"Hello, {name}!"

result = greet("Alice")
print(result)   # Hello, Alice!

# Always write docstrings — explain WHAT and WHY, not HOW
def calculate_bmi(weight_kg, height_m):
    """
    Calculate Body Mass Index (BMI).
    
    Args:
        weight_kg: Weight in kilograms
        height_m: Height in meters
    
    Returns:
        float: BMI value
    
    Example:
        >>> calculate_bmi(70, 1.75)
        22.86
    """
    return round(weight_kg / height_m ** 2, 2)

print(calculate_bmi(70, 1.75))  # 22.86
```

### 6.2 Parameters & Arguments

```python
# Default parameters
def create_user(username, role="user", is_active=True):
    return {
        "username": username,
        "role": role,
        "is_active": is_active
    }

# Call with positional args
print(create_user("alice"))
# {'username': 'alice', 'role': 'user', 'is_active': True}

# Call with keyword args (order doesn't matter)
print(create_user("bob", is_active=False, role="admin"))
# {'username': 'bob', 'role': 'admin', 'is_active': False}

# *args — variable positional arguments
def sum_all(*numbers):
    """Sum any number of arguments."""
    total = 0
    for n in numbers:
        total += n
    return total

print(sum_all(1, 2, 3))          # 6
print(sum_all(1, 2, 3, 4, 5))    # 15

# **kwargs — variable keyword arguments
def print_info(**kwargs):
    """Print any key-value pairs."""
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print_info(name="Alice", age=25, city="Jakarta")
# name: Alice
# age: 25
# city: Jakarta
```

### 6.3 Return Values

```python
# Return multiple values (returns a tuple)
def min_max(numbers):
    """Return the minimum and maximum of a list."""
    return min(numbers), max(numbers)

low, high = min_max([3, 1, 4, 1, 5, 9, 2, 6])
print(f"Min: {low}, Max: {high}")  # Min: 1, Max: 9

# Return early
def find_user(users, user_id):
    """Find a user by ID. Returns None if not found."""
    for user in users:
        if user["id"] == user_id:
            return user   # exit immediately when found
    return None           # explicit: no user found

users = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
]
user = find_user(users, 2)
if user:
    print(f"Found: {user['name']}")  # Found: Bob
```

### 6.4 Scope

```python
# LEGB Rule: Local → Enclosing → Global → Built-in
x = "global"

def outer():
    x = "enclosing"
    
    def inner():
        x = "local"
        print(x)   # local
    
    inner()
    print(x)       # enclosing

outer()
print(x)           # global

# global keyword (avoid when possible — use function parameters instead)
counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print(counter)  # 2
```

### 6.5 Lambda Functions

```python
# Lambda — small anonymous functions
double = lambda x: x * 2
print(double(5))  # 10

# Most useful with sorted(), map(), filter()
users = [
    {"name": "Charlie", "age": 30},
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 35},
]

# Sort by age
sorted_users = sorted(users, key=lambda u: u["age"])
for u in sorted_users:
    print(f"{u['name']}: {u['age']}")
# Alice: 25
# Charlie: 30
# Bob: 35

# filter() — keep items that match a condition
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda n: n % 2 == 0, numbers))
print(evens)  # [2, 4, 6, 8, 10]

# map() — transform each item
doubled = list(map(lambda n: n * 2, numbers))
print(doubled)  # [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
```

---

## 7. Data Structures

### 7.1 Lists

```python
# Mutable, ordered sequence
items = [1, 2, 3, 4, 5]

# CRUD operations
items.append(6)           # add to end: [1,2,3,4,5,6]
items.insert(0, 0)        # insert at index: [0,1,2,3,4,5,6]
items.remove(3)           # remove by value: [0,1,2,4,5,6]
popped = items.pop()      # remove & return last: 6, list=[0,1,2,4,5]
popped_at = items.pop(0)  # remove & return at index: 0, list=[1,2,4,5]

# Slicing
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[2:5])    # [2, 3, 4]
print(numbers[:3])     # [0, 1, 2]
print(numbers[7:])     # [7, 8, 9]
print(numbers[::2])    # [0, 2, 4, 6, 8] (every other)
print(numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] (reversed)

# Useful methods
nums = [3, 1, 4, 1, 5, 9, 2, 6]
print(len(nums))         # 8
print(sorted(nums))      # [1, 1, 2, 3, 4, 5, 6, 9] (new list)
nums.sort()              # sort in place
print(nums.count(1))     # 2 (how many times 1 appears)
print(nums.index(5))     # 4 (index of first occurrence)
```

### 7.2 Dictionaries

```python
# Key-value pairs, mutable, ordered (Python 3.7+)
user = {
    "id": 1,
    "name": "Alice",
    "email": "alice@example.com",
    "role": "admin",
    "is_active": True,
}

# Access
print(user["name"])                    # Alice
print(user.get("age", "unknown"))      # unknown (safe — no KeyError)

# Modify
user["age"] = 25                       # add/update key
user.update({"city": "Jakarta", "age": 26})  # update multiple keys

# Delete
del user["is_active"]                  # remove key
removed = user.pop("role", None)       # remove & return (safe)

# Iteration
for key in user:
    print(key)                         # iterates keys

for key, value in user.items():
    print(f"{key}: {value}")

# Checking existence
if "name" in user:
    print("Name exists")

# Dictionary comprehension
squares = {n: n**2 for n in range(1, 6)}
print(squares)  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Practical: count occurrences
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
print(word_count)  # {'apple': 3, 'banana': 2, 'cherry': 1}
```

### 7.3 Tuples

```python
# Immutable, ordered sequence — use for data that shouldn't change
point = (10, 20)
rgb = (255, 128, 0)

x, y = point          # unpacking
r, g, b = rgb

# Tuples are faster than lists for fixed data
# Use tuples for: coordinates, return values, config constants
STATUS_CODES = (200, 201, 204, 400, 401, 403, 404, 500)
```

### 7.4 Sets

```python
# Unordered, unique items — great for membership testing and deduplication
tags = {"python", "backend", "api"}

tags.add("database")
tags.discard("missing")   # remove if exists, no error if not

# Deduplication pattern
numbers = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(numbers))
print(unique)   # [1, 2, 3, 4] (order may vary)

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a & b)    # {3, 4}     — intersection
print(a | b)    # {1,2,3,4,5,6} — union
print(a - b)    # {1, 2}     — difference
print(a ^ b)    # {1,2,5,6}  — symmetric difference

# Membership test is O(1) in sets (vs O(n) in lists!)
valid_methods = {"GET", "POST", "PUT", "DELETE", "PATCH"}
method = "GET"
if method in valid_methods:
    print("Valid HTTP method")
```

---

## 8. Error Handling

> Error handling is NOT optional. Production code fails. Handle it properly.

### 8.1 try / except / else / finally

```python
# Basic structure
try:
    # code that might fail
    result = 10 / 0
except ZeroDivisionError:
    # handle specific error
    print("Cannot divide by zero!")

# Full structure
def read_number_from_input(prompt):
    try:
        value = input(prompt)
        number = int(value)
        result = 100 / number
    except ValueError:
        print(f"'{value}' is not a valid number.")
        return None
    except ZeroDivisionError:
        print("Cannot divide by zero.")
        return None
    else:
        # runs ONLY if no exception occurred
        print(f"Success: {result}")
        return result
    finally:
        # ALWAYS runs — cleanup code goes here
        print("Input attempt complete.")
```

### 8.2 Common Exceptions

```python
# Know these — you'll see them constantly

# ValueError — wrong type of value
int("abc")          # ValueError: invalid literal

# TypeError — wrong type
"hello" + 5         # TypeError: can only concatenate str (not "int") to str

# KeyError — key not in dict
d = {"a": 1}
d["b"]              # KeyError: 'b'

# IndexError — index out of range
lst = [1, 2, 3]
lst[10]             # IndexError: list index out of range

# FileNotFoundError — file doesn't exist
open("nonexistent.txt")  # FileNotFoundError

# AttributeError — object has no attribute
None.strip()        # AttributeError: 'NoneType' has no attribute 'strip'

# Catching multiple exceptions
try:
    data = {}
    value = int(data["key"])
except (KeyError, ValueError, TypeError) as e:
    print(f"Data error: {type(e).__name__}: {e}")

# Catching any exception (use sparingly!)
try:
    risky_operation()
except Exception as e:
    print(f"Unexpected error: {e}")
    raise   # re-raise — don't silently swallow errors!
```

### 8.3 Raising Exceptions

```python
# Raise exceptions when inputs are invalid
def create_user(username, age):
    """Create a user with validation."""
    if not username:
        raise ValueError("Username cannot be empty")
    if not isinstance(username, str):
        raise TypeError(f"Username must be str, got {type(username).__name__}")
    if age < 0 or age > 150:
        raise ValueError(f"Age must be between 0 and 150, got {age}")
    
    return {"username": username, "age": age}

# Custom exceptions — define domain-specific errors
class UserNotFoundError(Exception):
    """Raised when a requested user does not exist."""
    pass

class InvalidCredentialsError(Exception):
    """Raised when login credentials are incorrect."""
    pass

def get_user(user_id, users_db):
    user = users_db.get(user_id)
    if user is None:
        raise UserNotFoundError(f"User with id={user_id} not found")
    return user

# Usage
users_db = {1: {"name": "Alice"}, 2: {"name": "Bob"}}
try:
    user = get_user(99, users_db)
except UserNotFoundError as e:
    print(f"Error: {e}")   # Error: User with id=99 not found
```

### 8.4 Context Managers

```python
# The 'with' statement — automatic cleanup
# Instead of:
f = open("file.txt")
try:
    data = f.read()
finally:
    f.close()   # must always close!

# Use this:
with open("file.txt") as f:
    data = f.read()
# f is automatically closed here, even if an exception occurred

# Write your own context manager
from contextlib import contextmanager

@contextmanager
def timer(label=""):
    import time
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        print(f"{label} took {elapsed:.3f}s")

with timer("Data processing"):
    # simulate work
    total = sum(range(1_000_000))
# Data processing took 0.042s
```

---

## 9. File I/O

> File I/O is fundamental for backend work — configs, logs, CSVs, JSON.

### 9.1 Reading Files

```python
# Read entire file
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# Read line by line (memory efficient for large files)
with open("data.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()   # remove newline and whitespace
        if line:              # skip empty lines
            print(line)

# Read all lines into a list
with open("data.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()   # ['line1\n', 'line2\n', ...]

# Better: read lines, strip, filter empty
with open("data.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]
```

### 9.2 Writing Files

```python
# Write (creates file, overwrites if exists)
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")

# Write multiple lines at once
lines = ["apple", "banana", "cherry"]
with open("fruits.txt", "w", encoding="utf-8") as f:
    f.writelines(f"{line}\n" for line in lines)

# Append (add to existing file)
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("New log entry\n")
```

### 9.3 Working with JSON

```python
import json

# Write JSON
data = {
    "users": [
        {"id": 1, "name": "Alice", "active": True},
        {"id": 2, "name": "Bob", "active": False},
    ],
    "total": 2
}

with open("users.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)   # indent=2 for readable formatting

# Read JSON
with open("users.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(loaded["total"])              # 2
print(loaded["users"][0]["name"])  # Alice

# JSON string conversion (useful for APIs)
json_str = json.dumps(data, indent=2)   # dict → string
parsed = json.loads(json_str)           # string → dict
```

### 9.4 Working with CSV

```python
import csv

# Write CSV
rows = [
    ["name", "age", "city"],           # header
    ["Alice", 25, "Jakarta"],
    ["Bob", 30, "Bandung"],
    ["Charlie", 28, "Surabaya"],
]

with open("users.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# Read CSV
with open("users.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)  # reads as dict (first row = header)
    for row in reader:
        print(f"{row['name']}: {row['city']}")
# Alice: Jakarta
# Bob: Bandung
# Charlie: Surabaya
```

### 9.5 File System Operations

```python
import os
import pathlib

# os.path — traditional way
print(os.path.exists("file.txt"))
print(os.path.isfile("file.txt"))
print(os.path.isdir("folder"))
print(os.path.join("folder", "subfolder", "file.txt"))

# pathlib — modern, recommended way
from pathlib import Path

p = Path("data/users.json")
print(p.exists())
print(p.name)           # users.json
print(p.stem)           # users
print(p.suffix)         # .json
print(p.parent)         # data

# Create directories
Path("output/logs").mkdir(parents=True, exist_ok=True)

# Read/write with pathlib
Path("notes.txt").write_text("Hello!\n", encoding="utf-8")
content = Path("notes.txt").read_text(encoding="utf-8")

# List files in a directory
for file in Path(".").glob("*.py"):
    print(file.name)

# Find all .json files recursively
for file in Path(".").rglob("*.json"):
    print(file)
```

---

## 10. Modules & Packages

### 10.1 Importing

```python
# Import full module
import os
import json
import math

print(math.pi)       # 3.141592653589793
print(math.sqrt(16)) # 4.0

# Import specific names
from pathlib import Path
from datetime import datetime, timedelta

# Import with alias
import json as j
from collections import defaultdict as dd

# Standard library modules you'll use constantly:
# os, sys, json, csv, pathlib, datetime, time,
# collections, itertools, functools, re, math, random,
# urllib, http, socket, threading, logging
```

### 10.2 Creating Your Own Modules

```python
# File: utils.py
def format_currency(amount, currency="IDR"):
    """Format a number as currency string."""
    return f"{currency} {amount:,.0f}"

def slugify(text):
    """Convert text to URL-friendly slug."""
    import re
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    return text

VALID_HTTP_METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE"}

# File: main.py
from utils import format_currency, slugify, VALID_HTTP_METHODS

print(format_currency(150000))         # IDR 150,000
print(slugify("Hello World! 123"))     # hello-world-123
print("GET" in VALID_HTTP_METHODS)     # True
```

### 10.3 Useful Standard Library Modules

```python
# datetime — working with dates/times
from datetime import datetime, timedelta

now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))  # 2024-01-15 14:30:00

tomorrow = now + timedelta(days=1)
diff = tomorrow - now
print(diff.days)     # 1

# collections — powerful data structures
from collections import Counter, defaultdict, deque

# Counter: count occurrences
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counter = Counter(words)
print(counter)                   # Counter({'apple': 3, 'banana': 2, 'cherry': 1})
print(counter.most_common(2))    # [('apple', 3), ('banana', 2)]

# defaultdict: dict with default values
graph = defaultdict(list)
graph["a"].append("b")   # no KeyError even though 'a' didn't exist
graph["a"].append("c")
print(dict(graph))        # {'a': ['b', 'c']}

# re — regular expressions
import re

email = "user@example.com"
pattern = r"^[\w.-]+@[\w.-]+\.\w{2,}$"
if re.match(pattern, email):
    print("Valid email")

# Extract numbers from string
text = "Order #1234 has 5 items totaling $199.99"
numbers = re.findall(r'\d+\.?\d*', text)
print(numbers)   # ['1234', '5', '199.99']
```

---

## 11. How the Internet Works (Parallel Track)

> Run this in parallel with Python fundamentals. Takes ~3 hours total.

### 11.1 The Request-Response Cycle

Every time you open a website, this happens:

```
You → DNS Lookup → IP Address
You → TCP Handshake → Server
You → HTTP Request → Server
Server → HTTP Response → You
```

### 11.2 DNS (Domain Name System)

DNS translates human-readable names to IP addresses.

```bash
# Try these in your terminal — don't just read, DO it

# Look up an IP address for a domain
nslookup google.com
dig google.com

# See all DNS records
dig google.com ANY

# Trace the DNS resolution path
dig +trace google.com
```

**How it works:**
1. You type `google.com`
2. Your computer asks the **recursive resolver** (usually your ISP or 8.8.8.8)
3. Resolver asks the **root nameserver** (`→ who handles .com?`)
4. Root says: ask Verisign's nameservers
5. Verisign says: ask Google's nameservers
6. Google's nameserver returns: `172.217.xx.xx`
7. Your browser connects to that IP

### 11.3 TCP/IP

**IP** — addressing (where to send packets)
**TCP** — reliable delivery (ensures all packets arrive in order)

```bash
# See network connections
ss -tuln
netstat -tuln

# Trace the route to a server
traceroute google.com
tracepath google.com

# See TCP handshake (SYN → SYN-ACK → ACK)
tcpdump -i any host google.com   # requires sudo
```

**TCP 3-way Handshake:**
```
Client ──── SYN ────────► Server   "I want to connect"
Client ◄─── SYN-ACK ──── Server   "OK, I'm ready"
Client ──── ACK ────────► Server   "Great, let's go"
```
After this, data flows. Every request starts with this.

### 11.4 HTTP — The Language of the Web

```bash
# Install curl if not present
sudo apt install curl -y

# Make a real HTTP request and see EVERYTHING
curl -v https://httpbin.org/get

# See response headers only
curl -I https://httpbin.org/get

# POST with JSON body
curl -X POST https://httpbin.org/post \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice", "age": 25}'

# See the full HTTP request and response
curl -v -X POST https://httpbin.org/post \
  -H "Content-Type: application/json" \
  -d '{"username": "alice"}'
```

**HTTP Request structure:**
```
POST /api/login HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer token123
Content-Length: 38

{"username": "alice", "password": "xxx"}
```

**HTTP Response structure:**
```
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 156
Set-Cookie: session=abc123

{"status": "success", "token": "eyJhb..."}
```

### 11.5 HTTP Methods

| Method | Purpose | Has Body? | Idempotent? |
|--------|---------|-----------|-------------|
| GET | Retrieve data | No | Yes |
| POST | Create resource | Yes | No |
| PUT | Replace resource | Yes | Yes |
| PATCH | Partial update | Yes | No |
| DELETE | Remove resource | No | Yes |

### 11.6 HTTP Status Codes (know these groups)

| Range | Meaning | Examples |
|-------|---------|---------|
| 2xx | Success | 200 OK, 201 Created, 204 No Content |
| 3xx | Redirect | 301 Moved Permanently, 302 Found |
| 4xx | Client Error | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found |
| 5xx | Server Error | 500 Internal Server Error, 503 Service Unavailable |

### 11.7 Make HTTP Requests in Python

```python
# Using the standard library (no pip install needed!)
import urllib.request
import json

# GET request
url = "https://httpbin.org/get"
with urllib.request.urlopen(url) as response:
    body = response.read().decode("utf-8")
    data = json.loads(body)
    print(f"Status: {response.status}")
    print(f"Headers: {dict(response.headers)}")
    print(f"Your IP: {data['origin']}")

# POST request
import urllib.parse

url = "https://httpbin.org/post"
payload = json.dumps({"username": "alice", "action": "login"}).encode("utf-8")

req = urllib.request.Request(
    url,
    data=payload,
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(req) as response:
    result = json.loads(response.read().decode("utf-8"))
    print(json.dumps(result, indent=2))
```

---

## 12. Mini Projects

### Project 1: Command-Line Task Manager

**Goal:** Build a task manager that saves tasks to a JSON file.

**Features:**
- Add tasks
- List tasks
- Mark tasks as done
- Delete tasks
- Persist data to `tasks.json`

```python
# tasks.py
import json
import os
from datetime import datetime
from pathlib import Path

TASKS_FILE = Path("tasks.json")

def load_tasks():
    """Load tasks from JSON file. Return empty list if file doesn't exist."""
    if not TASKS_FILE.exists():
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Warning: Could not load tasks: {e}")
        return []

def save_tasks(tasks):
    """Save tasks to JSON file."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2)
    except IOError as e:
        raise RuntimeError(f"Failed to save tasks: {e}") from e

def add_task(title, priority="medium"):
    """Add a new task. Priority: low, medium, high."""
    valid_priorities = {"low", "medium", "high"}
    if priority not in valid_priorities:
        raise ValueError(f"Priority must be one of {valid_priorities}")
    
    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1
    
    task = {
        "id": task_id,
        "title": title,
        "priority": priority,
        "done": False,
        "created_at": datetime.now().isoformat(),
    }
    
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Added task #{task_id}: {title}")
    return task

def list_tasks(show_done=False):
    """List all tasks. Optionally include completed tasks."""
    tasks = load_tasks()
    
    if not tasks:
        print("No tasks found. Add one with: add <title>")
        return
    
    filtered = tasks if show_done else [t for t in tasks if not t["done"]]
    
    priority_order = {"high": 0, "medium": 1, "low": 2}
    filtered.sort(key=lambda t: priority_order[t["priority"]])
    
    priority_icons = {"high": "🔴", "medium": "🟡", "low": "🟢"}
    
    print(f"\n{'ID':>3} {'St':>2} {'Pri':>6}  Title")
    print("-" * 50)
    for task in filtered:
        status = "✓" if task["done"] else "○"
        icon = priority_icons[task["priority"]]
        print(f"{task['id']:>3} {status:>2} {icon} {task['priority']:<6}  {task['title']}")
    print(f"\n{len(filtered)} task(s) shown.\n")

def complete_task(task_id):
    """Mark a task as done."""
    tasks = load_tasks()
    
    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print(f"Task #{task_id} is already done.")
                return
            task["done"] = True
            task["completed_at"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"✅ Task #{task_id} marked as done: {task['title']}")
            return
    
    raise ValueError(f"Task #{task_id} not found")

def delete_task(task_id):
    """Delete a task permanently."""
    tasks = load_tasks()
    original_count = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    
    if len(tasks) == original_count:
        raise ValueError(f"Task #{task_id} not found")
    
    save_tasks(tasks)
    print(f"🗑️  Deleted task #{task_id}")

def main():
    """Main CLI loop."""
    print("📝 Task Manager — type 'help' for commands")
    
    commands_help = """
Commands:
  add <title> [priority]  Add a task (priority: low/medium/high, default: medium)
  list                    List pending tasks
  list all                List all tasks including done
  done <id>               Mark task as complete
  delete <id>             Delete a task
  help                    Show this help
  quit                    Exit
"""
    
    while True:
        try:
            raw = input("› ").strip()
            if not raw:
                continue
            
            parts = raw.split()
            cmd = parts[0].lower()
            
            if cmd == "quit" or cmd == "exit":
                print("Goodbye!")
                break
            
            elif cmd == "help":
                print(commands_help)
            
            elif cmd == "add":
                if len(parts) < 2:
                    print("Usage: add <title> [priority]")
                    continue
                # Last word might be priority
                if len(parts) > 2 and parts[-1] in ("low", "medium", "high"):
                    title = " ".join(parts[1:-1])
                    priority = parts[-1]
                else:
                    title = " ".join(parts[1:])
                    priority = "medium"
                add_task(title, priority)
            
            elif cmd == "list":
                show_done = len(parts) > 1 and parts[1] == "all"
                list_tasks(show_done)
            
            elif cmd == "done":
                if len(parts) < 2:
                    print("Usage: done <id>")
                    continue
                task_id = int(parts[1])
                complete_task(task_id)
            
            elif cmd == "delete":
                if len(parts) < 2:
                    print("Usage: delete <id>")
                    continue
                task_id = int(parts[1])
                delete_task(task_id)
            
            else:
                print(f"Unknown command: '{cmd}'. Type 'help' for commands.")
        
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
```

**Run it:**
```bash
python3 tasks.py
```

---

### Project 2: Log File Analyzer

**Goal:** Parse a server log file, extract statistics, and write a report.

```python
# log_analyzer.py
import re
import json
from pathlib import Path
from datetime import datetime
from collections import Counter, defaultdict

# Sample log format (Apache/Nginx combined log format):
# 127.0.0.1 - - [03/Jan/2024:10:15:30 +0700] "GET /api/users HTTP/1.1" 200 1234
LOG_PATTERN = re.compile(
    r'(\d+\.\d+\.\d+\.\d+)'   # IP
    r' - - '
    r'\[(.+?)\]'               # datetime
    r' "(\w+) (.+?) HTTP/\d+\.\d+"'  # method, path
    r' (\d+)'                  # status code
    r' (\d+|-)'                # response size
)

def parse_log_line(line):
    """Parse a single Apache/Nginx log line. Returns dict or None."""
    match = LOG_PATTERN.match(line)
    if not match:
        return None
    
    ip, dt_str, method, path, status, size = match.groups()
    
    return {
        "ip": ip,
        "datetime": dt_str,
        "method": method,
        "path": path,
        "status": int(status),
        "size": int(size) if size != "-" else 0,
    }

def analyze_logs(log_file_path):
    """Analyze a log file and return statistics."""
    path = Path(log_file_path)
    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {log_file_path}")
    
    stats = {
        "total_requests": 0,
        "parsed_requests": 0,
        "status_codes": Counter(),
        "methods": Counter(),
        "top_paths": Counter(),
        "top_ips": Counter(),
        "error_paths": Counter(),   # paths with 4xx/5xx
        "total_bytes": 0,
    }
    
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            stats["total_requests"] += 1
            entry = parse_log_line(line)
            
            if entry is None:
                continue
            
            stats["parsed_requests"] += 1
            stats["status_codes"][entry["status"]] += 1
            stats["methods"][entry["method"]] += 1
            stats["top_paths"][entry["path"]] += 1
            stats["top_ips"][entry["ip"]] += 1
            stats["total_bytes"] += entry["size"]
            
            if entry["status"] >= 400:
                stats["error_paths"][entry["path"]] += 1
    
    return stats

def generate_report(stats, output_file="report.txt"):
    """Write an analysis report to a text file."""
    lines = []
    lines.append("=" * 60)
    lines.append("  LOG FILE ANALYSIS REPORT")
    lines.append(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 60)
    
    lines.append(f"\n📊 SUMMARY")
    lines.append(f"  Total requests:  {stats['total_requests']:,}")
    lines.append(f"  Parsed OK:       {stats['parsed_requests']:,}")
    lines.append(f"  Total data sent: {stats['total_bytes'] / 1024 / 1024:.2f} MB")
    
    # Error rate
    error_count = sum(
        v for k, v in stats["status_codes"].items() if k >= 400
    )
    if stats["parsed_requests"] > 0:
        error_rate = error_count / stats["parsed_requests"] * 100
        lines.append(f"  Error rate:      {error_rate:.1f}%")
    
    lines.append(f"\n📡 HTTP STATUS CODES")
    for code, count in sorted(stats["status_codes"].items()):
        bar = "█" * min(count, 40)
        lines.append(f"  {code}  {count:>6,}  {bar}")
    
    lines.append(f"\n🔧 HTTP METHODS")
    for method, count in stats["methods"].most_common():
        lines.append(f"  {method:<8} {count:>6,}")
    
    lines.append(f"\n🔥 TOP 10 PATHS")
    for path, count in stats["top_paths"].most_common(10):
        lines.append(f"  {count:>6,}  {path}")
    
    lines.append(f"\n🌍 TOP 10 IPs")
    for ip, count in stats["top_ips"].most_common(10):
        lines.append(f"  {count:>6,}  {ip}")
    
    if stats["error_paths"]:
        lines.append(f"\n❌ TOP ERROR PATHS (4xx/5xx)")
        for path, count in stats["error_paths"].most_common(10):
            lines.append(f"  {count:>6,}  {path}")
    
    lines.append("\n" + "=" * 60)
    
    report = "\n".join(lines)
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(report)
    print(f"\n✅ Report saved to {output_file}")

def create_sample_log(output_path="sample.log", num_lines=100):
    """Generate a sample log file for testing."""
    import random
    
    ips = ["192.168.1.1", "10.0.0.5", "172.16.0.10", "203.0.113.42", "198.51.100.7"]
    paths = ["/api/users", "/api/products", "/api/orders", "/api/login",
             "/api/missing", "/api/admin", "/", "/static/app.js"]
    methods = ["GET"] * 7 + ["POST"] * 2 + ["DELETE"]  # weighted
    statuses = [200] * 60 + [201] * 10 + [404] * 15 + [500] * 10 + [401] * 5
    
    with open(output_path, "w", encoding="utf-8") as f:
        for _ in range(num_lines):
            ip = random.choice(ips)
            method = random.choice(methods)
            path = random.choice(paths)
            status = random.choice(statuses)
            size = random.randint(200, 5000) if status < 400 else random.randint(50, 300)
            dt = "03/Jan/2024:10:15:30 +0700"
            f.write(f'{ip} - - [{dt}] "{method} {path} HTTP/1.1" {status} {size}\n')
    
    print(f"📄 Created sample log: {output_path} ({num_lines} lines)")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2 or sys.argv[1] == "sample":
        create_sample_log()
        log_file = "sample.log"
    else:
        log_file = sys.argv[1]
    
    try:
        print(f"Analyzing: {log_file}\n")
        stats = analyze_logs(log_file)
        generate_report(stats)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
```

**Run it:**
```bash
# Generate sample log and analyze it
python3 log_analyzer.py sample

# Analyze your own log
python3 log_analyzer.py /var/log/nginx/access.log
```

---

## 13. Week 1–2 Checklist

Use this to track your progress. Don't move to Week 3 until you can check everything.

### Python Fundamentals

- [ ] Can explain the difference between `==` and `is`
- [ ] Can write a function with `*args` and `**kwargs`
- [ ] Can write a list comprehension from scratch
- [ ] Can explain what `try/except/else/finally` each do
- [ ] Can read and write JSON files
- [ ] Can read a CSV file using `csv.DictReader`
- [ ] Can use `pathlib.Path` for file operations
- [ ] Understand what a `with` statement does and why
- [ ] Can create a custom exception class
- [ ] Can use `Counter` and `defaultdict` from `collections`
- [ ] Can explain the LEGB scope rule

### Internet Fundamentals

- [ ] Can explain what happens step-by-step when you type `google.com`
- [ ] Can explain the TCP 3-way handshake
- [ ] Know the difference between GET, POST, PUT, PATCH, DELETE
- [ ] Can read HTTP response headers and understand what they mean
- [ ] Can use `curl -v` to see a full HTTP request/response
- [ ] Can make an HTTP request using Python's `urllib`

### Projects Completed

- [ ] Built the command-line Task Manager (`tasks.py`)
  - [ ] Add/list/complete/delete tasks work correctly
  - [ ] Data persists between runs (saved to `tasks.json`)
  - [ ] Handles errors gracefully (invalid input, file errors)
- [ ] Built the Log Analyzer (`log_analyzer.py`)
  - [ ] Parses log lines using regex
  - [ ] Counts status codes, methods, top paths
  - [ ] Writes a formatted report to a file

### Stretch Goals (if you finish early)

- [ ] Add a `search <keyword>` command to the task manager
- [ ] Add date filtering to the log analyzer (e.g., show only 5xx errors from today)
- [ ] Make the task manager export tasks to CSV
- [ ] Try using `http.server` to serve your log report as HTML

---

## 📚 References

| Resource | What to use it for |
|---------|-------------------|
| [Python Official Docs](https://docs.python.org/3/) | Primary reference — bookmark this |
| [Python Standard Library](https://docs.python.org/3/library/) | What's available without pip |
| [Real Python](https://realpython.com) | Deep-dives on specific topics |
| [httpbin.org](https://httpbin.org) | Test HTTP requests interactively |
| `python3 -m pydoc <topic>` | Read docs in your terminal |

---

> **Next up → Week 3–4:** Build a raw HTTP server without any framework.
> You'll understand what FastAPI and Django are actually doing.
