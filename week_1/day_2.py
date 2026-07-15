# use raising

from contextlib import contextmanager
from importlib import _bootstrap
def create_user(username, age):
    if not username:
        raise ValueError("Username cannot be empty")
    if not isinstance(username, str):
        raise TypeError(f"Username nyst be str, got {type(username).__name__}")
    if age < 18:
        raise ValueError("Age must be at least 18")
    return {"username": username, "age": age}

@contextmanager
def timer(label=""):
    import time
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        print(f"Time taken for {label}: {elapsed:.4f} seconds")

with timer("Data processing"):
    total = sum(range(1_000_000))

# use default dict
from collections import defaultdict

graph = defaultdict(list)
graph[1].append(2)
graph[1].append(3)
graph[2].append(3)
print(dict(graph))
