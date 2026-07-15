name = "Alice"
age = 25
height = 165.5
is_active= True
nothing = None

print(type(name))
print(type(age))
print(type(height))

# strings
greeting = "hello world"
multiline = """
        This is a
        multiline string
        """

# use print 
print(f"User {name} height is {height} cm")
print("using multiline")
print(multiline)

sentence = "    hello world     "
print(sentence.strip()) # remove whitespace
print(sentence.lower())
print(sentence.upper())
print(sentence.replace("world", "python"))
print(sentence.split())
print(sentence.startswith("hell"))

# safe int
def safe_int(value, default=0):
    try:
        return int(value)
    except (ValueError, TypeError):
        return default

print(safe_int("123"))
print(safe_int("abc", 100))
print(safe_int(None))

# array
fruits = ["apple", "banana","cherry"]
for fr in fruits:
    print(fr)

# use index
for i,fr in enumerate(fruits):
    print(f"index :{i} has value {fr}")

# while
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    print(f"Attempt {attempts + 1}")
    attempts += 1
else:
    print("done")

# global variable
counter = 19

def increament():
    global counter
    counter +=1

increament()
increament()
print(f"Global counter value is {counter}")

# use lambda
users = [
    {"name": "Charlie", "age": 30},
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 35},
]

sorted_users = sorted(users, key=lambda u:u["age"])
for usr in sorted_users:
    print(f"User : {usr['name']} is {usr['age']} years old")

# coba kl pake numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sorted_numbers = sorted(numbers, key=lambda n: n % 2, reverse=False)
print(f"Sorted numbers : {sorted_numbers}")

# use tuples
def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(f"Sum all: {sum_all(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)}")

# use max min
def max_min(*numbers):
    return max(numbers), min(numbers)

print(f"Max and min: {max_min(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)}")

# use dictionary
user = {
    "id":1,
    "name":"Alice",
    "role":"admin"
}

# access
print(f"User name is: {user['name']}")
print(f"User role is: {user.get('role', 'guest')}")


# dictionary comprehension
squared = {n: n**2 for n in range(1,6)}
print(f"Squared numbers: {squared}")

# unordered
tags = {"python", "backend","api"}
tags.add("django")

print(f"Tags: {tags}")

# remove
tags.discard("api")
print(f"Tags after remove : {tags}")

# use set
numbers = set([1,2,2,3,4,4,5])
numbers.add(6)
numbers.remove(2)
print(f"numbers : {numbers}")

# basic structure
try:
    result = 10/0
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("cleanup")
