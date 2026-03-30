# Python & FastAPI Interview Preparation (2 YOE)

---

## Topics Overview

### 1. Python Core Fundamentals

- Data types (mutable vs immutable)
- List, Dict, Set, Tuple operations and comprehensions
- String manipulation
- `*args` and `**kwargs`
- Decorators and closures
- Generators and iterators (`yield`, `next()`)
- Context managers (`with` statement, `__enter__`/`__exit__`)
- Exception handling (try/except/else/finally, custom exceptions)
- Lambda functions, `map`, `filter`, `reduce`
- Type hints and annotations
- Shallow copy vs deep copy
- Global Interpreter Lock (GIL)
- `__init__`, `__new__`, `__repr__`, `__str__` dunder methods
- Scope: LEGB rule (Local, Enclosing, Global, Built-in)

### 2. Object-Oriented Programming (OOP)

- Classes, objects, `self`
- Inheritance (single, multiple, MRO)
- Polymorphism and method overriding
- Encapsulation (name mangling, `_private`, `__dunder`)
- Abstract classes and interfaces (`abc` module)
- `@staticmethod` vs `@classmethod` vs instance methods
- `@property` decorator
- Composition vs inheritance
- Dataclasses (`@dataclass`)

### 3. Python Advanced Topics

- Metaclasses
- Descriptors
- `asyncio` fundamentals (`async`/`await`, event loop, tasks)
- Threading vs multiprocessing vs asyncio
- Memory management and garbage collection
- Weak references
- `collections` module (`defaultdict`, `OrderedDict`, `Counter`, `deque`, `namedtuple`)
- `functools` (`lru_cache`, `partial`, `wraps`)
- `itertools` (common patterns)
- Walrus operator `:=`
- Pattern matching (3.10+)
- `__slots__`

### 4. Data Structures & Algorithms

- Time and space complexity (Big O)
- Arrays, linked lists, stacks, queues
- Hash maps / dictionaries internals
- Trees, graphs (BFS, DFS)
- Sorting algorithms (at least know built-in `sorted()` uses Timsort)
- Two pointers, sliding window
- Recursion and dynamic programming basics
- Common problems: anagram, palindrome, two sum, reverse linked list

### 5. FastAPI Core

- Path operations (`@app.get`, `@app.post`, etc.)
- Path parameters and query parameters
- Request body with Pydantic models
- Response models and status codes
- Form data and file uploads
- Dependency injection system (`Depends()`)
- Middleware
- CORS configuration
- Error handling (`HTTPException`, custom exception handlers)
- Lifespan events (`@app.on_event("startup")`, lifespan context manager)
- `APIRouter` for modular routing
- Background tasks (`BackgroundTasks`)

### 6. Pydantic (v2)

- Model definition and validation
- Field validators (`@field_validator`, `@model_validator`)
- `Field()` with defaults, aliases, constraints
- Nested models
- `model_dump()`, `model_validate()`
- Config (`model_config`)
- Discriminated unions
- Custom types and serializers

### 7. FastAPI Advanced

- Async endpoints vs sync endpoints (when to use which)
- WebSockets
- OAuth2 and JWT authentication
- Role-based access control
- Rate limiting
- Pagination patterns
- API versioning strategies
- OpenAPI/Swagger customization
- Testing with `TestClient` (from `httpx`)
- `Depends()` chaining and overriding in tests

### 8. Databases & ORMs

- SQLAlchemy (Core vs ORM)
- Async database access (`asyncpg`, `databases`, `SQLAlchemy async`)
- Alembic migrations
- Connection pooling
- N+1 query problem
- Transactions and rollback
- Raw SQL vs ORM trade-offs
- MongoDB with `motor` or `beanie` (if applicable)

### 9. REST API Design

- HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Status codes (200, 201, 204, 400, 401, 403, 404, 409, 422, 500)
- Idempotency
- REST principles and constraints
- Pagination (offset vs cursor)
- Filtering, sorting, searching
- HATEOAS (conceptual)
- API versioning (URL, header, query param)
- Request validation and error responses

### 10. Authentication & Security

- JWT (access token, refresh token flow)
- OAuth2 with password flow
- Hashing passwords (`bcrypt`, `passlib`)
- CORS, CSRF, XSS basics
- HTTPS, TLS
- Rate limiting and throttling
- Input validation / SQL injection prevention
- Environment variables for secrets

### 11. Testing

- `pytest` fundamentals (fixtures, parametrize, markers)
- Mocking (`unittest.mock`, `patch`, `MagicMock`)
- FastAPI `TestClient`
- Test database setup/teardown
- Unit vs integration vs E2E testing
- Code coverage
- Async test support (`pytest-asyncio`)

### 12. DevOps & Deployment

- Docker (Dockerfile for Python/FastAPI, multi-stage builds)
- Docker Compose
- CI/CD basics
- Environment variables and config management
- Gunicorn + Uvicorn workers
- Logging (`logging` module, structured logging)
- Health check endpoints
- Monitoring basics (Prometheus, Grafana conceptual)

### 13. System Design (Light)

- Caching strategies (Redis)
- Message queues (Celery, RabbitMQ, Kafka conceptual)
- Microservices vs monolith
- Database scaling (read replicas, sharding basics)
- Load balancing
- API Gateway pattern

### 14. Version Control & Collaboration

- Git branching strategies
- Pull request best practices
- Code review etiquette
- Conventional commits

---

## Questions & Answers

### Python Core

**1. What is the difference between a list and a tuple?**

A **list** is mutable (can be changed after creation) while a **tuple** is immutable (cannot be modified once created). Lists use `[]`, tuples use `()`.

```python
my_list = [1, 2, 3]
my_list[0] = 10       # works

my_tuple = (1, 2, 3)
my_tuple[0] = 10      # TypeError: 'tuple' object does not support item assignment
```

Tuples are hashable (can be dictionary keys), slightly faster, and use less memory. Use tuples for fixed collections (e.g., coordinates, DB rows) and lists for collections that need modification.

---

**2. What are mutable and immutable types in Python? Give examples.**

- **Immutable:** `int`, `float`, `str`, `tuple`, `frozenset`, `bool`, `bytes` — once created, their value cannot change. Any "modification" creates a new object.
- **Mutable:** `list`, `dict`, `set`, `bytearray`, custom objects — can be changed in place.

```python
a = "hello"
id_before = id(a)
a += " world"
id_after = id(a)
print(id_before == id_after)  # False — new object created

b = [1, 2]
id_before = id(b)
b.append(3)
id_after = id(b)
print(id_before == id_after)  # True — same object mutated
```

---

**3. How does dictionary hashing work internally?**

Python dicts use a **hash table**. When you insert a key, Python calls `hash(key)` to get an integer, then computes an index into an internal array using `hash % table_size`. The value is stored at that index.

On **collision** (two keys map to same index), Python uses **open addressing** (probing) to find the next available slot. Keys must be **hashable** (immutable types like `str`, `int`, `tuple`). Since Python 3.7, dicts maintain **insertion order**.

Lookup, insertion, and deletion are **O(1)** average case.

---

**4. Explain `*args` and `**kwargs` with an example.**

- `*args` collects extra **positional** arguments as a tuple.
- `**kwargs` collects extra **keyword** arguments as a dictionary.

```python
def demo(required, *args, **kwargs):
    print(f"required: {required}")
    print(f"args: {args}")          # tuple
    print(f"kwargs: {kwargs}")      # dict

demo("a", "b", "c", x=1, y=2)
# required: a
# args: ('b', 'c')
# kwargs: {'x': 1, 'y': 2}
```

You can also **unpack** with them: `func(*[1,2,3])` and `func(**{"a": 1})`.

---

**5. What is a decorator? Write a custom decorator that logs function execution time.**

A decorator is a function that wraps another function to extend its behavior without modifying it. It takes a function as input and returns a new function.

```python
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)

slow_function()  # slow_function took 1.0012s
```

`@wraps(func)` preserves the original function's name and docstring.

---

**6. What is the difference between `@staticmethod` and `@classmethod`?**

```python
class MyClass:
    class_var = "hello"

    @staticmethod
    def static_method():
        # No access to class or instance — just a regular function namespaced under the class
        return "I don't know about the class"

    @classmethod
    def class_method(cls):
        # Receives the CLASS as first argument (not instance)
        return f"class_var is {cls.class_var}"

    def instance_method(self):
        # Receives the INSTANCE as first argument
        return f"I am {self}"
```

- **`@staticmethod`**: No `self` or `cls`. Utility function that belongs to the class namespace.
- **`@classmethod`**: Gets `cls` as first arg. Used for alternative constructors, accessing class-level data. Works correctly with inheritance.

---

**7. Explain Python's GIL. How does it affect multithreading?**

The **Global Interpreter Lock (GIL)** is a mutex in CPython that allows only **one thread to execute Python bytecode at a time**. Even on multi-core CPUs, Python threads cannot achieve true parallelism for CPU-bound work.

- **CPU-bound tasks:** GIL is a bottleneck. Use `multiprocessing` instead to bypass it (each process has its own GIL).
- **I/O-bound tasks:** GIL is released during I/O operations (file reads, network calls, `time.sleep`), so threading still provides concurrency benefits.

```python
import multiprocessing  # for CPU-bound parallelism
import threading        # for I/O-bound concurrency
import asyncio          # for I/O-bound concurrency (single-threaded)
```

---

**8. What is a generator? How is it different from a list comprehension?**

A generator produces items **lazily** (one at a time) using `yield`, whereas a list comprehension creates the entire list in memory.

```python
# List comprehension — all in memory at once
squares_list = [x**2 for x in range(1_000_000)]  # ~8MB

# Generator expression — yields one at a time
squares_gen = (x**2 for x in range(1_000_000))    # ~120 bytes

# Generator function
def squares(n):
    for i in range(n):
        yield i ** 2
```

Generators are **memory efficient** for large datasets and support **infinite sequences**. You can only iterate once; once exhausted, they're done.

---

**9. Explain the `yield` keyword. What is `send()` on a generator?**

`yield` pauses a function and returns a value to the caller. The function's state is preserved and resumes from where it left off on the next `next()` call.

`send(value)` resumes the generator AND sends a value back INTO the generator:

```python
def accumulator():
    total = 0
    while True:
        value = yield total
        total += value

gen = accumulator()
next(gen)          # Initialize: returns 0 (first yield)
gen.send(10)       # Returns 10 (total = 0 + 10)
gen.send(20)       # Returns 30 (total = 10 + 20)
gen.send(5)        # Returns 35 (total = 30 + 5)
```

---

**10. What is a closure in Python?**

A closure is a function that **remembers variables from its enclosing scope** even after that scope has finished executing.

```python
def outer(x):
    def inner(y):
        return x + y    # inner "closes over" x
    return inner

add_five = outer(5)
print(add_five(3))   # 8 — remembers x=5
print(add_five(10))  # 15
```

The inner function retains a reference to the enclosing scope's variables. This is the foundation for decorators and factory functions.

---

**11. Explain the LEGB scope rule.**

Python resolves variable names in this order:

1. **L**ocal — inside the current function
2. **E**nclosing — in the enclosing function (for nested functions/closures)
3. **G**lobal — at the module level
4. **B**uilt-in — Python's built-in names (`len`, `print`, etc.)

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)     # "local" (L)

    inner()
    print(x)         # "enclosing" (E)

outer()
print(x)             # "global" (G)
```

Use `global` keyword to modify global variables, `nonlocal` for enclosing scope variables.

---

**12. What is the difference between `==` and `is`?**

- `==` checks **value equality** (calls `__eq__`)
- `is` checks **identity** (same object in memory, compares `id()`)

```python
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)    # True  — same values
print(a is b)    # False — different objects

c = a
print(a is c)    # True  — same object

# Use `is` for None checks:
if x is None:    # correct
if x == None:    # works but not Pythonic
```

---

**13. Explain shallow copy vs deep copy.**

- **Shallow copy** creates a new object but references the same nested objects.
- **Deep copy** creates a new object AND recursively copies all nested objects.

```python
import copy

original = [[1, 2], [3, 4]]

shallow = copy.copy(original)
shallow[0][0] = 99
print(original[0][0])  # 99 — nested list is shared!

original2 = [[1, 2], [3, 4]]
deep = copy.deepcopy(original2)
deep[0][0] = 99
print(original2[0][0])  # 1 — completely independent
```

`list.copy()`, `dict.copy()`, slicing `[:]` all produce **shallow copies**.

---

**14. How does Python manage memory? What is garbage collection and reference counting?**

Python uses **reference counting** as its primary memory management mechanism. Every object has a count of references pointing to it. When the count drops to **zero**, the memory is immediately freed.

```python
a = [1, 2, 3]    # refcount = 1
b = a             # refcount = 2
del a             # refcount = 1
del b             # refcount = 0 → freed
```

For **circular references** (A references B, B references A), reference counting alone can't free them. Python uses a **generational garbage collector** (`gc` module) that detects and breaks cycles. It has 3 generations — new objects are in gen 0, surviving objects are promoted to gen 1, then gen 2.

---

**15. What are context managers? How do you write a custom one?**

Context managers manage resources (files, connections, locks) using `with` statements, ensuring proper setup and cleanup.

**Class-based:**
```python
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()
        return False  # don't suppress exceptions

with FileManager("test.txt", "w") as f:
    f.write("hello")
```

**Generator-based (simpler):**
```python
from contextlib import contextmanager

@contextmanager
def file_manager(filename, mode):
    f = open(filename, mode)
    try:
        yield f
    finally:
        f.close()
```

---

**16. What are dunder/magic methods? Name five and their use cases.**

Dunder (double underscore) methods let you define how objects behave with built-in operations:

| Method | Triggered by |
|--------|-------------|
| `__init__` | `MyClass()` — constructor |
| `__str__` | `str(obj)`, `print(obj)` — human-readable |
| `__repr__` | `repr(obj)` — developer/debug representation |
| `__len__` | `len(obj)` |
| `__getitem__` | `obj[key]` — indexing/subscript |
| `__eq__` | `obj1 == obj2` |
| `__hash__` | `hash(obj)` — needed for dict keys/sets |
| `__iter__` | `for item in obj` |
| `__call__` | `obj()` — make instances callable |
| `__add__` | `obj1 + obj2` |

---

**17. What is the difference between `__str__` and `__repr__`?**

- `__repr__` is for **developers** — unambiguous, ideally can recreate the object. Called by `repr()` and in the REPL.
- `__str__` is for **end users** — readable, friendly. Called by `str()` and `print()`.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"

p = Point(1, 2)
print(repr(p))  # Point(1, 2)
print(str(p))   # (1, 2)
print(p)        # (1, 2) — uses __str__
```

If only one is defined, define `__repr__` — `str()` falls back to it.

---

**18. What is `__slots__` and when would you use it?**

By default, Python stores instance attributes in a `__dict__` (a dictionary per instance). `__slots__` replaces it with a fixed set of attribute slots, saving memory and improving speed.

```python
class WithDict:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class WithSlots:
    __slots__ = ('x', 'y')
    def __init__(self, x, y):
        self.x = x
        self.y = y

# WithSlots uses ~40% less memory per instance
# Cannot add arbitrary attributes: obj.z = 3 → AttributeError
```

Use when you have **millions of instances** of simple objects (e.g., data points, ORM rows).

---

**19. How does exception handling work? What goes in `else` vs `finally`?**

```python
try:
    result = 10 / x
except ZeroDivisionError as e:
    print(f"Error: {e}")       # runs if exception occurs
else:
    print(f"Result: {result}") # runs ONLY if no exception
finally:
    print("Always runs")       # runs no matter what (cleanup)
```

- **`else`**: Executes only if `try` block succeeds. Keeps the "happy path" separate from error handling.
- **`finally`**: Always executes — even if there's a `return` statement. Used for cleanup (closing files, releasing locks).

---

**20. Write a custom exception class.**

```python
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"Cannot withdraw ${amount}. Balance is ${balance}."
        )

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount

try:
    account = BankAccount(100)
    account.withdraw(150)
except InsufficientFundsError as e:
    print(e)            # Cannot withdraw $150. Balance is $100.
    print(e.balance)    # 100
```

---

**21. What is the walrus operator `:=`?**

The walrus operator (`:=`, introduced in Python 3.8) assigns a value to a variable **as part of an expression**.

```python
# Without walrus
data = input("Enter: ")
while data != "quit":
    print(f"You said: {data}")
    data = input("Enter: ")

# With walrus — avoids duplication
while (data := input("Enter: ")) != "quit":
    print(f"You said: {data}")

# In list comprehensions
results = [y for x in range(10) if (y := x**2) > 20]

# In if statements
if (n := len(items)) > 10:
    print(f"Too many items: {n}")
```

---

**22. Explain list comprehension vs generator expression.**

```python
# List comprehension — creates full list in memory
squares = [x**2 for x in range(1000)]  # list object

# Generator expression — lazy, yields one at a time
squares = (x**2 for x in range(1000))  # generator object
```

| Feature | List Comp | Generator Expr |
|---------|-----------|----------------|
| Syntax | `[...]` | `(...)` |
| Memory | All in memory | One item at a time |
| Reusable | Yes (iterate multiple times) | No (single pass) |
| Speed | Faster for small data | Better for large/infinite data |

Use generators when you only need to iterate once and the dataset is large.

---

**23. What is `functools.lru_cache`? When would you use it?**

`lru_cache` is a decorator that memoizes function results, caching the return value for each unique set of arguments. LRU = Least Recently Used.

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

fibonacci(100)  # instant — without cache this would take forever

fibonacci.cache_info()   # hits, misses, maxsize, currsize
fibonacci.cache_clear()  # clear the cache
```

Use for pure functions (same input = same output) with expensive computation, like recursive problems, API calls with same params, or DB lookups.

---

**24. What is the difference between `defaultdict`, `OrderedDict`, and `Counter`?**

```python
from collections import defaultdict, OrderedDict, Counter

# defaultdict — provides default value for missing keys
dd = defaultdict(list)
dd["key"].append(1)  # no KeyError, auto-creates empty list

# OrderedDict — remembers insertion order (redundant since Python 3.7, but has
# extra methods like move_to_end() and equality checks consider order)
od = OrderedDict()
od["a"] = 1
od["b"] = 2
od.move_to_end("a")  # {'b': 2, 'a': 1}

# Counter — counts occurrences of elements
c = Counter("abracadabra")
# Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})
c.most_common(2)  # [('a', 5), ('b', 2)]
```

---

**25. Explain the `property` decorator.**

`@property` lets you define getter/setter/deleter methods that behave like attributes, enabling controlled access to instance data.

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32

t = Temperature(25)
print(t.celsius)      # 25 — calls getter
print(t.fahrenheit)   # 77.0 — computed property
t.celsius = 30        # calls setter with validation
```

---

**26. What is monkey patching?**

Monkey patching is dynamically modifying a class or module at runtime.

```python
class Dog:
    def speak(self):
        return "Woof"

def new_speak(self):
    return "Meow"

Dog.speak = new_speak       # monkey patch

d = Dog()
print(d.speak())  # "Meow"
```

**Use cases:** Testing (mocking), hotfixes in production, extending third-party libraries.
**Risks:** Hard to debug, breaks expectations, maintainability nightmare. Avoid in production; prefer proper inheritance or composition.

---

**27. How do you make a class iterable?**

Implement `__iter__` (returns an iterator) and `__next__` (returns next value or raises `StopIteration`):

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

for num in Countdown(5):
    print(num)  # 5, 4, 3, 2, 1
```

Or simply implement `__iter__` as a generator:
```python
class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        for i in range(self.start, 0, -1):
            yield i
```

---

**28. What is the difference between `import module` and `from module import *`?**

- `import module` — imports the module namespace. Access via `module.func()`. Clean, explicit.
- `from module import *` — imports ALL public names into current namespace. **Dangerous** — can cause name collisions, makes it unclear where names come from, breaks linters.

```python
import os
os.path.join(...)       # clear where join comes from

from os.path import *
join(...)               # ambiguous — which join?
```

Best practice: `from module import specific_name` or `import module`.

---

**29. Explain `__init__` vs `__new__`.**

- `__new__` creates the instance (called first). It's a static method that returns the new object.
- `__init__` initializes the instance (called second). It receives the already-created object.

```python
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        self.value = 42

a = Singleton()
b = Singleton()
print(a is b)  # True — same instance
```

`__new__` is rarely overridden. Main use cases: singletons, immutable types (tuple, str), metaclasses.

---

**30. What are type hints? How does `Optional`, `Union`, `Literal` work?**

Type hints are annotations that document expected types. They don't enforce at runtime but are used by tools like mypy.

```python
from typing import Optional, Union, Literal

def greet(name: str) -> str:
    return f"Hello, {name}"

# Optional[X] = X | None
def find_user(id: int) -> Optional[str]:
    return "Alice" if id == 1 else None

# Union[X, Y] = X or Y
def process(value: Union[int, str]) -> str:
    return str(value)

# Python 3.10+ syntax
def process(value: int | str) -> str:
    return str(value)

# Literal — restrict to specific values
def set_color(color: Literal["red", "green", "blue"]) -> None:
    pass
```

---

### OOP

**31. Explain the four pillars of OOP with Python examples.**

1. **Encapsulation** — bundling data and methods, hiding internals.
```python
class Account:
    def __init__(self):
        self.__balance = 0  # private

    def deposit(self, amount):
        self.__balance += amount
```

2. **Abstraction** — hiding complex implementation behind simple interface.
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass
```

3. **Inheritance** — deriving new classes from existing ones.
```python
class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof"
```

4. **Polymorphism** — same interface, different behavior.
```python
shapes = [Circle(5), Rectangle(3, 4)]
for shape in shapes:
    print(shape.area())  # different implementation, same method
```

---

**32. What is MRO (Method Resolution Order)? How does Python resolve it?**

MRO is the order in which Python looks up methods in a class hierarchy. Python uses the **C3 linearization** algorithm.

```python
class A:
    def method(self):
        return "A"

class B(A):
    def method(self):
        return "B"

class C(A):
    def method(self):
        return "C"

class D(B, C):
    pass

print(D.__mro__)
# (D, B, C, A, object)

print(D().method())  # "B" — follows MRO
```

You can inspect it with `ClassName.__mro__` or `ClassName.mro()`.

---

**33. What is the diamond problem? How does Python handle it?**

The diamond problem occurs when a class inherits from two classes that share a common ancestor, creating ambiguity about which method to call.

```
     A
    / \
   B   C
    \ /
     D
```

Python solves this with **C3 linearization (MRO)**. It creates a deterministic, consistent order. `super()` follows the MRO, not the direct parent.

```python
class A:
    def greet(self):
        print("A")

class B(A):
    def greet(self):
        print("B")
        super().greet()

class C(A):
    def greet(self):
        print("C")
        super().greet()

class D(B, C):
    def greet(self):
        print("D")
        super().greet()

D().greet()
# D → B → C → A (follows MRO, each super() calls next in chain)
```

---

**34. Explain abstract classes. How do you create one in Python?**

Abstract classes define a common interface that subclasses must implement. You cannot instantiate an abstract class directly.

```python
from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        pass

    @abstractmethod
    def refund(self, transaction_id: str) -> bool:
        pass

    def log(self, message: str):  # concrete method is fine
        print(f"LOG: {message}")

class StripeProcessor(PaymentProcessor):
    def process_payment(self, amount):
        return True

    def refund(self, transaction_id):
        return True

# PaymentProcessor()          # TypeError: Can't instantiate abstract class
StripeProcessor().log("ok")   # Works
```

---

**35. What is composition? When would you prefer it over inheritance?**

Composition means a class **contains** instances of other classes instead of inheriting from them. "Has-a" vs "is-a".

```python
class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()  # composition: Car HAS an Engine

    def start(self):
        return self.engine.start()
```

**Prefer composition when:**
- Classes don't have a true "is-a" relationship
- You need to combine behaviors from multiple sources
- You want loose coupling and flexibility
- The inheritance hierarchy is getting deep/complex

**Use inheritance when:** There's a genuine "is-a" relationship (Dog is an Animal).

---

**36. What are dataclasses? How are they different from regular classes?**

Dataclasses auto-generate `__init__`, `__repr__`, `__eq__`, and other boilerplate for classes that primarily hold data.

```python
from dataclasses import dataclass, field

@dataclass
class User:
    name: str
    email: str
    age: int = 0
    tags: list = field(default_factory=list)

u1 = User("Alice", "alice@test.com", 30)
u2 = User("Alice", "alice@test.com", 30)
print(u1)         # User(name='Alice', email='alice@test.com', age=30, tags=[])
print(u1 == u2)   # True — auto-generated __eq__

@dataclass(frozen=True)  # immutable
class Point:
    x: float
    y: float
```

vs regular class where you'd manually write `__init__`, `__repr__`, `__eq__`, etc.

---

**37. Explain polymorphism with duck typing in Python.**

"If it walks like a duck and quacks like a duck, it's a duck." Python doesn't check the type — it checks if the object has the right method.

```python
class Duck:
    def speak(self):
        return "Quack"

class Dog:
    def speak(self):
        return "Woof"

class Cat:
    def speak(self):
        return "Meow"

def make_speak(animal):
    print(animal.speak())  # doesn't care about type, just needs .speak()

make_speak(Duck())  # Quack
make_speak(Dog())   # Woof
make_speak(Cat())   # Meow
```

No inheritance needed. Python relies on **protocols** (structural typing) rather than explicit interfaces.

---

**38. How do you implement operator overloading?**

Override dunder methods corresponding to operators:

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):        # v1 + v2
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):       # v * 3
        return Vector(self.x * scalar, self.y * scalar)

    def __eq__(self, other):         # v1 == v2
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):         # v1 < v2
        return abs(self) < abs(other)

    def __abs__(self):               # abs(v)
        return (self.x**2 + self.y**2)**0.5

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v = Vector(1, 2) + Vector(3, 4)  # Vector(4, 6)
```

---

**39. What is encapsulation? How is it achieved in Python (name mangling)?**

Encapsulation restricts direct access to an object's internals.

- `public` — no prefix: `self.name` — accessible everywhere
- `_protected` — single underscore: `self._name` — convention only, "internal use"
- `__private` — double underscore: `self.__name` — **name mangling** applies

```python
class MyClass:
    def __init__(self):
        self.public = 1
        self._protected = 2
        self.__private = 3

obj = MyClass()
print(obj.public)         # 1
print(obj._protected)     # 2 (works, but convention says don't)
# print(obj.__private)    # AttributeError!
print(obj._MyClass__private)  # 3 — name mangling: __name → _ClassName__name
```

Name mangling prevents accidental override in subclasses, but it's not true access control — just a convention.

---

**40. What is a mixin class?**

A mixin is a class that provides specific functionality to be "mixed in" to other classes via multiple inheritance. It's not meant to stand alone.

```python
class JsonMixin:
    def to_json(self):
        import json
        return json.dumps(self.__dict__)

class LogMixin:
    def log(self, message):
        print(f"[{self.__class__.__name__}] {message}")

class User(JsonMixin, LogMixin):
    def __init__(self, name, email):
        self.name = name
        self.email = email

u = User("Alice", "alice@test.com")
print(u.to_json())   # {"name": "Alice", "email": "alice@test.com"}
u.log("created")      # [User] created
```

Mixins should be small, focused, and not require their own `__init__`.

---

### Async Python

**41. What is `asyncio`? Explain the event loop.**

`asyncio` is Python's built-in library for writing concurrent code using `async`/`await`. The **event loop** is the core — it runs tasks, handles I/O callbacks, and schedules coroutines.

```python
import asyncio

async def fetch_data():
    print("Start fetching")
    await asyncio.sleep(2)  # simulates I/O, releases control to event loop
    print("Done fetching")
    return {"data": 1}

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())  # creates event loop, runs main, closes loop
```

The event loop runs one thing at a time but switches between tasks when they `await`, giving the illusion of parallelism. It's single-threaded.

---

**42. What is the difference between `async def` and regular `def`?**

- `def` creates a regular function — returns a value when called.
- `async def` creates a **coroutine function** — returns a coroutine object when called (doesn't execute immediately). Must be `await`ed or scheduled in an event loop.

```python
def sync_func():
    return 42

async def async_func():
    return 42

sync_func()       # returns 42 immediately
async_func()      # returns <coroutine object> — NOT 42!
await async_func() # returns 42 (inside an async context)
```

---

**43. Explain `await`. What happens when you `await` a coroutine?**

`await` **pauses** the current coroutine and yields control back to the event loop. The event loop can then run other tasks. When the awaited operation completes, the coroutine resumes.

```python
async def main():
    print("Before")
    await asyncio.sleep(1)  # pause here, event loop does other work
    print("After")           # resumes after 1 second
```

You can only `await`:
- Coroutines (`async def` functions)
- Tasks (`asyncio.create_task()`)
- Futures
- Objects with `__await__` method

---

**44. What is `asyncio.gather()` vs `asyncio.wait()`?**

```python
# gather — run multiple coroutines concurrently, returns results in order
results = await asyncio.gather(
    fetch_user(1),
    fetch_user(2),
    fetch_user(3),
)
# results = [user1, user2, user3] — ordered

# wait — more control, returns (done, pending) sets
done, pending = await asyncio.wait(
    [fetch_user(1), fetch_user(2)],
    return_when=asyncio.FIRST_COMPLETED  # or ALL_COMPLETED
)
```

| Feature | `gather` | `wait` |
|---------|----------|--------|
| Returns | Ordered list of results | Sets of (done, pending) |
| Error handling | Raises first error (or `return_exceptions=True`) | Check each task |
| Cancellation | Cancels all if one fails (optional) | Manual |
| Order | Preserved | Not preserved |

---

**45. How do you run async code from sync code?**

```python
import asyncio

async def my_coroutine():
    return "hello"

# Method 1: asyncio.run() — creates new event loop
result = asyncio.run(my_coroutine())

# Method 2: Get existing loop (if running, e.g., in Jupyter)
loop = asyncio.get_event_loop()
result = loop.run_until_complete(my_coroutine())

# Method 3: In an already running loop (use nest_asyncio or threading)
import threading

def run_in_thread():
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(my_coroutine())
    loop.close()
```

---

**46. What is the difference between threading, multiprocessing, and asyncio?**

| Feature | Threading | Multiprocessing | Asyncio |
|---------|-----------|-----------------|---------|
| Concurrency type | Preemptive | Parallel | Cooperative |
| GIL impact | Blocked for CPU | Bypasses GIL | Single thread |
| Best for | I/O-bound | CPU-bound | I/O-bound (many connections) |
| Memory | Shared | Separate per process | Shared |
| Overhead | Moderate | High (process creation) | Low |
| Complexity | Race conditions, locks | IPC complexity | Async/await learning curve |

```python
# Threading — I/O bound with shared state
import threading
t = threading.Thread(target=func)

# Multiprocessing — CPU bound
from multiprocessing import Process
p = Process(target=func)

# Asyncio — high-concurrency I/O
await asyncio.gather(task1(), task2())
```

---

**47. When would you use asyncio vs threading?**

**Use asyncio when:**
- Many I/O-bound tasks (thousands of network requests, DB queries)
- You control the code and can use `async`/`await`
- Web servers (FastAPI, aiohttp)
- WebSocket connections

**Use threading when:**
- Calling blocking libraries that don't support async
- Simple I/O parallelism (a few concurrent file operations)
- Legacy code integration
- CPU-bound work that releases the GIL (numpy, C extensions)

---

**48. What is an `asyncio.Semaphore` and when would you use it?**

A semaphore limits the number of concurrent tasks. Useful for rate limiting API calls, database connections, etc.

```python
import asyncio

semaphore = asyncio.Semaphore(5)  # max 5 concurrent

async def fetch(url):
    async with semaphore:  # only 5 can enter at a time
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                return await response.text()

async def main():
    urls = [f"https://api.example.com/{i}" for i in range(100)]
    tasks = [fetch(url) for url in urls]
    results = await asyncio.gather(*tasks)  # 100 tasks, but max 5 concurrent
```

---

### FastAPI

**49. What is FastAPI? How is it different from Flask and Django?**

FastAPI is a modern, high-performance Python web framework built on Starlette (ASGI) and Pydantic.

| Feature | FastAPI | Flask | Django |
|---------|---------|-------|--------|
| Type | ASGI (async) | WSGI (sync) | WSGI (sync) |
| Speed | Very fast (Starlette + Uvicorn) | Moderate | Moderate |
| Validation | Built-in (Pydantic) | Manual / extensions | Forms/serializers |
| Docs | Auto-generated OpenAPI/Swagger | Manual | DRF has it |
| Async | Native | Limited | Limited (3.1+) |
| Learning curve | Easy | Easy | Steeper |
| Use case | APIs, microservices | Small apps, APIs | Full-stack web apps |

---

**50. How does FastAPI achieve high performance?**

- Built on **Starlette** (one of the fastest Python ASGI frameworks)
- Runs on **Uvicorn** (ASGI server using `uvloop`, a fast event loop written in C)
- **Async native** — non-blocking I/O for concurrent requests
- **Pydantic v2** — validation using Rust-based `pydantic-core`
- Minimal overhead on top of Starlette
- Benchmarks comparable to **Node.js and Go** for I/O-bound workloads

---

**51. Explain path parameters vs query parameters with examples.**

```python
# Path parameters — part of the URL, required
@app.get("/users/{user_id}")
def get_user(user_id: int):  # /users/42
    return {"user_id": user_id}

# Query parameters — after ?, optional by default
@app.get("/users")
def list_users(skip: int = 0, limit: int = 10):  # /users?skip=0&limit=10
    return {"skip": skip, "limit": limit}

# Combined
@app.get("/users/{user_id}/posts")
def get_user_posts(user_id: int, page: int = 1):
    # /users/42/posts?page=2
    return {"user_id": user_id, "page": page}
```

Path params identify a **specific resource**, query params **filter/paginate** results.

---

**52. How do you define a request body in FastAPI?**

Use Pydantic models:

```python
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: int | None = None

@app.post("/users", status_code=201)
def create_user(user: UserCreate):
    # user is validated automatically
    return {"name": user.name, "email": user.email}
```

FastAPI auto-parses the JSON body, validates against the Pydantic model, and returns 422 with details if validation fails.

---

**53. What is Pydantic and why does FastAPI use it?**

Pydantic is a data validation library that uses Python type hints. FastAPI uses it for:

- **Request validation** — auto-validates path/query params and request bodies
- **Response serialization** — filters and serializes outgoing data
- **Documentation** — generates JSON Schema for OpenAPI docs
- **Type safety** — IDE autocompletion and type checking

```python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    name: str
    age: int

    @field_validator("age")
    @classmethod
    def age_must_be_positive(cls, v):
        if v < 0:
            raise ValueError("Age must be positive")
        return v

User(name="Alice", age=-1)  # ValidationError
```

---

**54. How do you add validation to request fields (min length, regex, etc.)?**

```python
from pydantic import BaseModel, Field
from typing import Annotated
from fastapi import Query, Path

class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: str = Field(pattern=r"^[\w.-]+@[\w.-]+\.\w+$")
    age: int = Field(ge=0, le=150)
    password: str = Field(min_length=8)

# For query/path params:
@app.get("/items")
def list_items(
    q: Annotated[str | None, Query(min_length=3, max_length=50)] = None,
    page: Annotated[int, Query(ge=1)] = 1,
):
    return {"q": q, "page": page}

@app.get("/items/{item_id}")
def get_item(item_id: Annotated[int, Path(gt=0)]):
    return {"item_id": item_id}
```

---

**55. What is the dependency injection system in FastAPI? Explain `Depends()`.**

`Depends()` lets you declare reusable logic that runs before your endpoint. FastAPI resolves dependencies automatically.

```python
from fastapi import Depends

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str = Depends(oauth2_scheme)):
    user = decode_token(token)
    if not user:
        raise HTTPException(status_code=401)
    return user

@app.get("/profile")
def profile(user: User = Depends(get_current_user)):
    return user
```

Dependencies can be functions, generators (with `yield` for cleanup), or classes. They support nesting and are cached per-request by default.

---

**56. How do you create nested dependencies?**

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    user = db.query(User).filter(User.token == token).first()
    return user

def get_admin_user(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Not an admin")
    return user

@app.delete("/users/{id}")
def delete_user(id: int, admin: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    # Dependency chain: oauth2_scheme → get_db → get_current_user → get_admin_user
    pass
```

---

**57. How do you override dependencies in tests?**

```python
from fastapi.testclient import TestClient

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)
response = client.get("/users")

# Clean up
app.dependency_overrides.clear()
```

---

**58. What is `APIRouter`? How do you structure a large FastAPI app?**

`APIRouter` lets you split your API into modular files:

```python
# app/routers/users.py
from fastapi import APIRouter
router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
def list_users():
    return []

@router.post("/")
def create_user():
    return {}

# app/main.py
from fastapi import FastAPI
from app.routers import users, products

app = FastAPI()
app.include_router(users.router)
app.include_router(products.router)
```

Typical structure:
```
app/
├── main.py
├── routers/
│   ├── users.py
│   └── products.py
├── models/
├── schemas/
├── services/
├── dependencies.py
└── config.py
```

---

**59. Explain middleware in FastAPI. Write a custom middleware.**

Middleware runs **before every request** and **after every response**. It wraps the entire request/response cycle.

```python
import time
from fastapi import FastAPI, Request

app = FastAPI()

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response
```

Execution order: Middleware 1 → Middleware 2 → Route handler → Middleware 2 → Middleware 1 (onion model).

---

**60. How do you handle CORS in FastAPI?**

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://myapp.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

In development, you might use `allow_origins=["*"]`, but in production, always whitelist specific origins.

---

**61. What is `HTTPException`? How do you create custom exception handlers?**

```python
from fastapi import HTTPException
from fastapi.responses import JSONResponse

# Built-in HTTPException
@app.get("/users/{id}")
def get_user(id: int):
    if id not in db:
        raise HTTPException(status_code=404, detail="User not found")

# Custom exception
class UserNotFoundError(Exception):
    def __init__(self, user_id: int):
        self.user_id = user_id

@app.exception_handler(UserNotFoundError)
async def user_not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"error": "user_not_found", "user_id": exc.user_id}
    )
```

---

**62. How do you handle file uploads in FastAPI?**

```python
from fastapi import UploadFile, File

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(contents)
    }

# Multiple files
@app.post("/upload-many")
async def upload_files(files: list[UploadFile] = File(...)):
    return {"filenames": [f.filename for f in files]}
```

---

**63. How do you return different response types (JSON, HTML, streaming)?**

```python
from fastapi.responses import JSONResponse, HTMLResponse, StreamingResponse, FileResponse

@app.get("/json")
def json_response():
    return JSONResponse(content={"key": "value"}, status_code=200)

@app.get("/html", response_class=HTMLResponse)
def html_response():
    return "<h1>Hello World</h1>"

@app.get("/file")
def file_response():
    return FileResponse("report.pdf", media_type="application/pdf")

@app.get("/stream")
def stream_response():
    def generate():
        for i in range(100):
            yield f"data: {i}\n\n"
    return StreamingResponse(generate(), media_type="text/event-stream")
```

---

**64. What are background tasks in FastAPI? When would you use them?**

Background tasks run **after the response is sent** — for non-critical work like sending emails, logging, notifications.

```python
from fastapi import BackgroundTasks

def send_email(email: str, message: str):
    # slow email sending logic
    pass

@app.post("/register")
async def register(email: str, background_tasks: BackgroundTasks):
    # ... create user
    background_tasks.add_task(send_email, email, "Welcome!")
    return {"message": "User created"}  # response sent immediately
```

For heavy/long-running tasks, use **Celery** with a message broker instead.

---

**65. How does FastAPI generate OpenAPI/Swagger docs automatically?**

FastAPI inspects your function signatures, type hints, Pydantic models, and docstrings to auto-generate an OpenAPI 3.x schema.

- **Swagger UI** — available at `/docs`
- **ReDoc** — available at `/redoc`
- **Raw JSON schema** — at `/openapi.json`

```python
@app.get("/users/{id}", summary="Get a user", tags=["Users"])
def get_user(id: int) -> UserResponse:
    """Retrieve a user by their ID. Returns 404 if not found."""
    pass
```

Everything — path params, query params, request bodies, response models, status codes — is reflected in the docs.

---

**66. Explain `response_model` and why it's important.**

`response_model` filters and validates the output, ensuring you don't leak internal fields (like passwords):

```python
class UserInDB(BaseModel):
    id: int
    name: str
    email: str
    hashed_password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

@app.get("/users/{id}", response_model=UserResponse)
def get_user(id: int):
    user = db.get(id)     # returns UserInDB with hashed_password
    return user            # response_model strips hashed_password automatically
```

---

**67. What is the difference between sync and async endpoints in FastAPI?**

- `async def` endpoints run on the **main event loop** thread. Use for async I/O (async DB, httpx, aiofiles).
- `def` (sync) endpoints run in a **thread pool** to avoid blocking the event loop. Use for blocking I/O (sync DB, file operations).

```python
@app.get("/async")
async def async_endpoint():
    data = await async_db.fetch("SELECT ...")  # non-blocking
    return data

@app.get("/sync")
def sync_endpoint():
    data = sync_db.query("SELECT ...")  # runs in threadpool, doesn't block
    return data
```

---

**68. When should you use `async def` vs `def` for an endpoint?**

- **Use `async def`** when: calling `await`-able code (async DB drivers, httpx, aioredis, etc.)
- **Use `def`** when: calling blocking/sync libraries (requests, psycopg2, SQLAlchemy sync, file I/O)

**Wrong:** `async def` + blocking call = blocks the entire event loop.
```python
@app.get("/bad")
async def bad():
    requests.get("https://...")  # BLOCKS the event loop!

@app.get("/good")
def good():
    requests.get("https://...")  # runs in thread pool, safe
```

---

**69. How do you implement JWT authentication in FastAPI?**

```python
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def create_access_token(data: dict, expires_delta: timedelta = timedelta(hours=1)):
    to_encode = data.copy()
    to_encode["exp"] = datetime.utcnow() + expires_delta
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401)
    except JWTError:
        raise HTTPException(status_code=401)
    return get_user_from_db(user_id)

@app.get("/protected")
async def protected_route(user=Depends(get_current_user)):
    return {"user": user.name}
```

---

**70. Explain OAuth2PasswordBearer and the token flow.**

`OAuth2PasswordBearer` tells FastAPI that the client sends a token in the `Authorization: Bearer <token>` header.

**Flow:**
1. Client sends `POST /token` with username + password (form data)
2. Server verifies credentials, creates a JWT, returns `{"access_token": "...", "token_type": "bearer"}`
3. Client includes `Authorization: Bearer <token>` in subsequent requests
4. Server extracts and validates the token via `Depends(oauth2_scheme)`

```python
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401)
    token = create_access_token(data={"sub": user.id})
    return {"access_token": token, "token_type": "bearer"}
```

---

**71. How do you implement role-based access control?**

```python
from enum import Enum

class Role(str, Enum):
    ADMIN = "admin"
    USER = "user"
    VIEWER = "viewer"

def require_role(*roles: Role):
    def dependency(current_user: User = Depends(get_current_user)):
        if current_user.role not in roles:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return current_user
    return dependency

@app.delete("/users/{id}", dependencies=[Depends(require_role(Role.ADMIN))])
async def delete_user(id: int):
    pass

@app.get("/reports")
async def get_reports(user=Depends(require_role(Role.ADMIN, Role.USER))):
    return []
```

---

**72. How do you handle database sessions in FastAPI (using Depends)?**

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

engine = create_engine("postgresql://user:pass@localhost/db")
SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db       # dependency provides the session
    finally:
        db.close()     # cleanup after request

@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

@app.post("/users")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
```

The `yield` + `finally` ensures the session is always closed, even if an exception occurs.

---

**73. How do you write tests for FastAPI endpoints?**

```python
from fastapi.testclient import TestClient

client = TestClient(app)

def test_create_user():
    response = client.post("/users", json={"name": "Alice", "email": "a@b.com"})
    assert response.status_code == 201
    assert response.json()["name"] == "Alice"

def test_get_user_not_found():
    response = client.get("/users/999")
    assert response.status_code == 404

def test_protected_route_no_token():
    response = client.get("/protected")
    assert response.status_code == 401

def test_protected_route_with_token():
    token = create_test_token()
    response = client.get("/protected", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
```

For async tests, use `httpx.AsyncClient` with `pytest-asyncio`.

---

### Pydantic

**74. How do you create a Pydantic model with default values?**

```python
from pydantic import BaseModel, Field
from datetime import datetime

class User(BaseModel):
    name: str
    email: str
    age: int = 0                                          # simple default
    role: str = "user"                                    # simple default
    tags: list[str] = Field(default_factory=list)         # mutable default (use factory!)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    bio: str | None = None                                # optional, defaults to None
```

Always use `default_factory` for mutable defaults (lists, dicts) to avoid shared state.

---

**75. What is `@field_validator`? Write a custom validator.**

```python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    name: str
    email: str
    age: int

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip()

    @field_validator("age")
    @classmethod
    def age_must_be_valid(cls, v):
        if v < 0 or v > 150:
            raise ValueError("Age must be between 0 and 150")
        return v

    @field_validator("email")
    @classmethod
    def email_must_contain_at(cls, v):
        if "@" not in v:
            raise ValueError("Invalid email")
        return v.lower()
```

---

**76. What is `@model_validator`? When would you use `mode="before"` vs `mode="after"`?**

`@model_validator` validates the **entire model** (cross-field validation).

```python
from pydantic import BaseModel, model_validator

class DateRange(BaseModel):
    start_date: str
    end_date: str

    @model_validator(mode="after")
    def end_after_start(self):
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be after start_date")
        return self

class RawInput(BaseModel):
    data: dict

    @model_validator(mode="before")
    @classmethod
    def preprocess(cls, values):
        # mode="before" — values are raw (dict), before field validation
        if isinstance(values, dict) and "DATA" in values:
            values["data"] = values.pop("DATA")
        return values
```

- `mode="before"` — runs on raw input dict **before** field validation. Good for data transformation.
- `mode="after"` — runs **after** all fields are validated. Good for cross-field checks.

---

**77. How do you handle optional fields and nullable fields?**

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str                       # required
    bio: str | None = None          # optional AND nullable (can be missing or null)
    age: int = 25                   # optional with default (not nullable)
    nickname: str | None            # required but can be null
```

- `field: str` — required, must be a string
- `field: str | None = None` — optional, can be string or None, defaults to None
- `field: str = "default"` — optional, defaults to "default"
- `field: str | None` — required in the payload, but can be explicitly null

---

**78. What is the difference between `model_dump()` and `model_validate()`?**

```python
class User(BaseModel):
    name: str
    age: int

# model_dump() — model → dict
user = User(name="Alice", age=30)
data = user.model_dump()                      # {"name": "Alice", "age": 30}
data = user.model_dump(exclude={"age"})       # {"name": "Alice"}
data = user.model_dump(exclude_none=True)     # excludes None fields

# model_validate() — dict → model (with validation)
user = User.model_validate({"name": "Bob", "age": 25})

# model_validate_json() — JSON string → model
user = User.model_validate_json('{"name": "Bob", "age": 25}')
```

In Pydantic v1, these were `.dict()` and `.parse_obj()`.

---

**79. How do you handle nested models and lists of models?**

```python
from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    name: str
    address: Address                        # nested model
    friends: list[str] = []                 # list of strings
    addresses: list[Address] = []           # list of nested models

user = User(
    name="Alice",
    address={"street": "123 Main", "city": "NYC", "zip_code": "10001"},
    addresses=[
        {"street": "456 Oak", "city": "LA", "zip_code": "90001"},
    ]
)
```

---

**80. What are discriminated unions in Pydantic?**

Discriminated unions let Pydantic pick the correct model from a union based on a **discriminator field**:

```python
from pydantic import BaseModel, Field
from typing import Annotated, Literal, Union

class Cat(BaseModel):
    type: Literal["cat"]
    meow_volume: int

class Dog(BaseModel):
    type: Literal["dog"]
    bark_volume: int

class Pet(BaseModel):
    animal: Annotated[Union[Cat, Dog], Field(discriminator="type")]

pet = Pet.model_validate({"animal": {"type": "cat", "meow_volume": 5}})
# animal is a Cat instance
```

Without discriminator, Pydantic tries each model in order (slower, ambiguous). With discriminator, it checks the field value and picks the right model instantly.

---

**81. How does Pydantic v2 differ from v1?**

| Feature | v1 | v2 |
|---------|----|----|
| Core | Pure Python | Rust-based (`pydantic-core`) — 5-50x faster |
| Method names | `.dict()`, `.parse_obj()` | `.model_dump()`, `.model_validate()` |
| Validators | `@validator` | `@field_validator`, `@model_validator` |
| Config | Inner `class Config` | `model_config = ConfigDict(...)` |
| Strict mode | No | Yes (`strict=True`) |
| JSON parsing | Via Python dict | Direct JSON → model (`model_validate_json`) |
| Required vs Optional | `Optional[str]` could mean default None | More explicit handling |

---

### Database & ORM

**82. How do you connect SQLAlchemy to FastAPI?**

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://user:pass@localhost/mydb"
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()
```

---

**83. What is the difference between SQLAlchemy Core and ORM?**

- **Core** — SQL expression language. You write queries as Python objects close to raw SQL. Faster, more control.
- **ORM** — Object-Relational Mapping. You define Python classes mapped to tables, interact with objects. More Pythonic, less SQL.

```python
# Core
stmt = select(users_table).where(users_table.c.age > 25)
result = connection.execute(stmt)

# ORM
users = session.query(User).filter(User.age > 25).all()
```

Use Core for performance-critical queries, ORM for standard CRUD and relationships.

---

**84. How do you handle database migrations with Alembic?**

```bash
# Initialize
alembic init alembic

# Edit alembic/env.py to point to your models and DB URL

# Auto-generate migration
alembic revision --autogenerate -m "create users table"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1

# View history
alembic history
```

Alembic compares your SQLAlchemy models against the current DB schema and generates migration scripts with `upgrade()` and `downgrade()` functions.

---

**85. What is the N+1 query problem? How do you solve it?**

N+1 occurs when you load a list of N objects, then issue an additional query for each one to load related data.

```python
# N+1 problem: 1 query for users + N queries for posts
users = session.query(User).all()
for user in users:
    print(user.posts)  # each access triggers a separate query

# Solution 1: Eager loading (joinedload)
from sqlalchemy.orm import joinedload
users = session.query(User).options(joinedload(User.posts)).all()

# Solution 2: Subquery loading
from sqlalchemy.orm import subqueryload
users = session.query(User).options(subqueryload(User.posts)).all()
```

`joinedload` does a single JOIN query. `subqueryload` does 2 queries (one for users, one for all related posts).

---

**86. Explain connection pooling.**

Connection pooling maintains a pool of reusable database connections instead of creating/closing a new connection per request (which is expensive).

```python
engine = create_engine(
    "postgresql://user:pass@localhost/db",
    pool_size=10,           # number of persistent connections
    max_overflow=20,        # extra connections allowed beyond pool_size
    pool_timeout=30,        # seconds to wait for a connection
    pool_recycle=1800,      # recycle connections after 30 minutes
    pool_pre_ping=True,     # test connection health before use
)
```

SQLAlchemy uses `QueuePool` by default. Benefits: reduced latency, controlled resource usage, connection reuse.

---

**87. How do you handle transactions in SQLAlchemy?**

```python
# Implicit — session auto-begins a transaction
db.add(user)
db.commit()     # commits transaction
# or
db.rollback()   # undoes changes

# Explicit — using context manager
from sqlalchemy.orm import Session

with Session(engine) as session:
    with session.begin():  # auto-commits on success, rolls back on exception
        session.add(user)
        session.add(order)

# Manual transaction control
try:
    db.add(user)
    db.add(order)
    db.commit()
except Exception:
    db.rollback()
    raise
```

---

**88. How do you use async SQLAlchemy with FastAPI?**

```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/db")
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

@app.get("/users")
async def list_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    return result.scalars().all()
```

Uses `asyncpg` driver for PostgreSQL, `aiosqlite` for SQLite.

---

**89. What is the repository pattern? How would you implement it?**

The repository pattern abstracts database operations behind an interface, separating business logic from data access.

```python
class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int) -> User | None:
        return self.db.query(User).filter(User.id == user_id).first()

    def get_all(self) -> list[User]:
        return self.db.query(User).all()

    def create(self, user_data: UserCreate) -> User:
        user = User(**user_data.model_dump())
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def delete(self, user_id: int) -> None:
        user = self.get_by_id(user_id)
        if user:
            self.db.delete(user)
            self.db.commit()

def get_user_repo(db: Session = Depends(get_db)):
    return UserRepository(db)

@app.get("/users/{id}")
def get_user(id: int, repo: UserRepository = Depends(get_user_repo)):
    return repo.get_by_id(id)
```

---

**90. How do you handle database sessions per request?**

Using FastAPI's dependency injection with a generator:

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

Each request gets its own session (created when the dependency is resolved). The `finally` block ensures cleanup even on exceptions. FastAPI caches the dependency per-request, so multiple dependencies using `Depends(get_db)` in the same request share the same session.

---

**91. What is optimistic vs pessimistic locking?**

**Optimistic locking** — assumes conflicts are rare. Uses a version column; checks at write time.
```python
class Product(Base):
    id = Column(Integer, primary_key=True)
    name = Column(String)
    version = Column(Integer, default=1)
    __mapper_args__ = {"version_id_col": version}

# SQLAlchemy auto-checks version on update; raises StaleDataError on conflict
```

**Pessimistic locking** — locks the row when reading so no one else can modify it.
```python
user = db.query(User).filter(User.id == 1).with_for_update().first()
# SELECT ... FOR UPDATE — row is locked until commit/rollback
user.balance -= 100
db.commit()  # lock released
```

Use optimistic when conflicts are rare (most web apps). Use pessimistic for critical operations (financial transactions, inventory).

---

### REST API Design

**92. What makes an API RESTful?**

REST (Representational State Transfer) constraints:
1. **Client-server** — separation of concerns
2. **Stateless** — each request contains all info needed (no server-side session)
3. **Cacheable** — responses indicate if they're cacheable
4. **Uniform interface** — consistent URLs, HTTP methods, and response formats
5. **Layered system** — client doesn't know if it's talking to end server or proxy
6. **Resource-based** — URLs represent resources (`/users/42`), not actions (`/getUser?id=42`)

---

**93. Explain idempotency. Which HTTP methods are idempotent?**

An idempotent operation produces the same result regardless of how many times it's called.

| Method | Idempotent | Safe |
|--------|-----------|------|
| GET | Yes | Yes |
| HEAD | Yes | Yes |
| PUT | Yes | No |
| DELETE | Yes | No |
| POST | **No** | No |
| PATCH | **No** (can be) | No |

`PUT /users/1 {name: "Alice"}` — same result every time.
`POST /users {name: "Alice"}` — creates a new user each time (not idempotent).

---

**94. When do you use PUT vs PATCH?**

- **PUT** — replaces the **entire** resource. Client sends the full object.
- **PATCH** — updates **partial** fields. Client sends only changed fields.

```
PUT /users/1      {"name": "Alice", "email": "a@b.com", "age": 30}
PATCH /users/1    {"age": 31}
```

PUT is idempotent. PATCH may or may not be (depends on implementation).

---

**95. How do you design pagination for a list endpoint?**

**Offset-based (simple, but slow for large offsets):**
```
GET /users?page=2&page_size=20
Response: { "items": [...], "total": 500, "page": 2, "page_size": 20 }
```

**Cursor-based (efficient for large datasets):**
```
GET /users?cursor=abc123&limit=20
Response: { "items": [...], "next_cursor": "def456" }
```

Cursor-based is better for real-time data (no skipped/duplicated items on inserts), and doesn't slow down for deep pages.

---

**96. What status code do you return for a successful creation? Deletion?**

- **Creation:** `201 Created` (with `Location` header pointing to new resource)
- **Deletion:** `204 No Content` (successful, no body) or `200 OK` (if returning the deleted item)
- **Update:** `200 OK` (returning updated resource) or `204 No Content`

---

**97. How do you handle API versioning?**

1. **URL path** (most common): `/api/v1/users`, `/api/v2/users`
2. **Header**: `Accept: application/vnd.myapi.v2+json`
3. **Query parameter**: `/users?version=2`

URL versioning is simplest and most widely used. Header versioning is "purest" REST but harder for clients.

---

**98. How do you design error responses consistently?**

```json
{
    "error": {
        "code": "VALIDATION_ERROR",
        "message": "Invalid input data",
        "details": [
            {
                "field": "email",
                "message": "Invalid email format"
            }
        ]
    },
    "request_id": "abc-123"
}
```

Rules: Always use the same shape. Include a machine-readable error code, human-readable message, field-level details for validation, and a request ID for debugging.

---

**99. What is HATEOAS?**

HATEOAS (Hypermedia As The Engine Of Application State) means API responses include links to related actions/resources:

```json
{
    "id": 1,
    "name": "Alice",
    "links": {
        "self": "/users/1",
        "posts": "/users/1/posts",
        "delete": "/users/1"
    }
}
```

Clients discover available actions from the response instead of hardcoding URLs. Rarely fully implemented in practice — most APIs are "REST-ish."

---

**100. How do you handle bulk operations in REST?**

```python
# Option 1: POST with array body
@app.post("/users/bulk")
def create_users(users: list[UserCreate]):
    return [create_user(u) for u in users]

# Option 2: PATCH for bulk update
@app.patch("/users/bulk")
def update_users(updates: list[UserUpdate]):
    results = []
    for update in updates:
        results.append(update_user(update.id, update))
    return results

# Option 3: Async batch processing
@app.post("/users/import")
def import_users(file: UploadFile, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_csv, file)
    return {"status": "processing", "job_id": "abc-123"}
```

---

**101. How do you handle partial updates?**

Use PATCH with Pydantic's `model_dump(exclude_unset=True)`:

```python
class UserUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None

@app.patch("/users/{id}")
def update_user(id: int, updates: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    update_data = updates.model_dump(exclude_unset=True)  # only fields that were sent
    for field, value in update_data.items():
        setattr(user, field, value)
    db.commit()
    return user
```

`exclude_unset=True` distinguishes between "field not sent" and "field sent as None."

---

### Testing

**102. What is `pytest`? How is it different from `unittest`?**

| Feature | pytest | unittest |
|---------|--------|----------|
| Syntax | Simple functions | Class-based (TestCase) |
| Assertions | Plain `assert` | `self.assertEqual()`, `self.assertTrue()` |
| Fixtures | `@pytest.fixture` (composable) | `setUp`/`tearDown` |
| Parametrize | `@pytest.mark.parametrize` | `subTest` (limited) |
| Plugins | Rich ecosystem (pytest-cov, pytest-asyncio) | Limited |
| Discovery | Automatic (test_*.py, test_*) | Needs runner |

```python
# pytest — clean and simple
def test_addition():
    assert 1 + 1 == 2

# unittest — verbose
class TestMath(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(1 + 1, 2)
```

---

**103. What are fixtures in pytest? How do you use them?**

Fixtures provide setup/teardown logic and shared test data:

```python
import pytest

@pytest.fixture
def user():
    return User(name="Alice", email="alice@test.com")

@pytest.fixture
def db_session():
    session = TestSessionLocal()
    yield session          # test runs here
    session.rollback()     # cleanup after test
    session.close()

def test_create_user(db_session, user):
    db_session.add(user)
    db_session.commit()
    assert db_session.query(User).count() == 1

# Scoped fixtures
@pytest.fixture(scope="session")  # once per test session
def engine():
    return create_engine("sqlite:///:memory:")
```

---

**104. How do you parametrize tests?**

```python
import pytest

@pytest.mark.parametrize("input,expected", [
    ("hello", 5),
    ("", 0),
    ("world", 5),
    ("hi there", 8),
])
def test_string_length(input, expected):
    assert len(input) == expected

@pytest.mark.parametrize("a,b,result", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
])
def test_addition(a, b, result):
    assert a + b == result
```

---

**105. How do you mock external API calls in tests?**

```python
from unittest.mock import patch, MagicMock

def get_weather(city):
    response = requests.get(f"https://api.weather.com/{city}")
    return response.json()

def test_get_weather():
    mock_response = MagicMock()
    mock_response.json.return_value = {"temp": 72}

    with patch("mymodule.requests.get", return_value=mock_response):
        result = get_weather("NYC")
        assert result["temp"] == 72

# Or using pytest-mock
def test_get_weather(mocker):
    mock_get = mocker.patch("mymodule.requests.get")
    mock_get.return_value.json.return_value = {"temp": 72}
    result = get_weather("NYC")
    assert result["temp"] == 72
```

---

**106. How do you test async functions?**

```python
import pytest
import pytest_asyncio

@pytest.mark.asyncio
async def test_async_function():
    result = await fetch_data()
    assert result == {"data": "value"}

@pytest_asyncio.fixture
async def async_client():
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.mark.asyncio
async def test_endpoint(async_client):
    response = await async_client.get("/users")
    assert response.status_code == 200
```

---

**107. What is the difference between unit, integration, and E2E tests?**

| Type | Scope | Speed | What it tests |
|------|-------|-------|---------------|
| **Unit** | Single function/class | Fast | Logic in isolation (mocked deps) |
| **Integration** | Multiple components | Medium | Components working together (real DB) |
| **E2E** | Entire system | Slow | Full user flow (real HTTP, real DB) |

**Testing pyramid:** Many unit tests, fewer integration tests, very few E2E tests.

---

**108. How do you set up a test database for FastAPI tests?**

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_TEST_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_TEST_URL)
TestSessionLocal = sessionmaker(bind=engine)

@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    def override_get_db():
        db = TestSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
```

---

**109. How do you achieve code coverage? What is a good target?**

```bash
pip install pytest-cov

pytest --cov=app --cov-report=html --cov-report=term
```

- **80%+** is a good general target
- **90%+** for critical business logic
- **100%** is usually not practical (diminishing returns)
- Focus on **meaningful coverage** — testing edge cases and business logic matters more than the percentage

---

### DevOps & Deployment

**110. Write a Dockerfile for a FastAPI application.**

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
ENV PATH=/root/.local/bin:$PATH
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Multi-stage build keeps the final image small by excluding build tools.

---

**111. What is the difference between Uvicorn and Gunicorn?**

- **Uvicorn** — ASGI server. Runs async Python apps. Single process by default.
- **Gunicorn** — WSGI process manager. Manages multiple worker processes.

For production, combine them:
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

Gunicorn manages 4 Uvicorn worker processes. Each worker handles async requests independently.

---

**112. How many Uvicorn workers should you use?**

Rule of thumb: `(2 × CPU cores) + 1`

```bash
# 4-core machine:
gunicorn app.main:app -w 9 -k uvicorn.workers.UvicornWorker

# Or calculate dynamically:
import multiprocessing
workers = multiprocessing.cpu_count() * 2 + 1
```

For async (I/O-bound) apps, you can use more workers since they spend most time waiting. For CPU-bound, match to core count.

---

**113. How do you handle environment variables and secrets?**

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    secret_key: str
    debug: bool = False
    redis_url: str = "redis://localhost"

    model_config = ConfigDict(env_file=".env")

settings = Settings()  # auto-reads from environment variables and .env file
```

Never commit `.env` or secrets to Git. Use secret managers (AWS Secrets Manager, Vault) in production.

---

**114. How do you implement health check endpoints?**

```python
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/health/ready")
async def readiness_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ready", "database": "connected"}
    except Exception:
        raise HTTPException(status_code=503, detail="Database unavailable")
```

- **Liveness** (`/health`) — app is running
- **Readiness** (`/health/ready`) — app can serve traffic (DB, cache connected)

---

**115. What logging best practices do you follow?**

```python
import logging
from pythonjsonlogger import jsonlogger

logger = logging.getLogger(__name__)

handler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter('%(asctime)s %(name)s %(levelname)s %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)

logger.info("User created", extra={"user_id": 42, "email": "a@b.com"})
```

Best practices:
- Use structured logging (JSON) for parsing by log aggregators
- Include request IDs for tracing
- Use appropriate levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- Don't log sensitive data (passwords, tokens)
- Log at service boundaries (incoming requests, outgoing calls)

---

**116. How do you structure a CI/CD pipeline for a Python API?**

```yaml
# .github/workflows/ci.yml
stages:
  1. Lint:     ruff check, mypy type checking
  2. Test:     pytest with coverage
  3. Build:    docker build, push to registry
  4. Deploy:   deploy to staging → run smoke tests → deploy to production
```

Key steps: lint → type check → unit tests → integration tests → build Docker image → push to registry → deploy to staging → smoke tests → deploy to production.

---

### System Design / Architecture

**117. How would you implement caching in a FastAPI app?**

```python
import redis.asyncio as redis
from fastapi import Depends

redis_client = redis.from_url("redis://localhost")

async def get_user_cached(user_id: int):
    cache_key = f"user:{user_id}"
    cached = await redis_client.get(cache_key)
    if cached:
        return json.loads(cached)

    user = await db.get_user(user_id)
    await redis_client.setex(cache_key, 300, json.dumps(user))  # TTL 300s
    return user
```

Strategies: Cache-aside (most common), write-through, write-behind. Invalidate cache on writes.

---

**118. How do you handle long-running tasks (Celery, background tasks)?**

- **FastAPI BackgroundTasks** — simple, in-process. Good for quick tasks (email, logging).
- **Celery** — distributed task queue with a broker (Redis/RabbitMQ). For heavy tasks (report generation, video processing).

```python
# Celery setup
from celery import Celery

celery_app = Celery("tasks", broker="redis://localhost:6379")

@celery_app.task
def generate_report(user_id):
    # heavy processing
    pass

# FastAPI endpoint
@app.post("/reports")
def create_report(user_id: int):
    task = generate_report.delay(user_id)
    return {"task_id": task.id}
```

---

**119. What is the difference between microservices and monolith?**

| Aspect | Monolith | Microservices |
|--------|----------|---------------|
| Deployment | Single unit | Independent services |
| Scaling | Scale everything | Scale individual services |
| Complexity | Simple initially | Complex (networking, discovery) |
| Data | Shared database | Database per service |
| Team | One team | Multiple teams |
| Failure | One failure can crash all | Isolated failures |

Start with a monolith. Move to microservices when you have clear service boundaries, scaling needs, and team size to support it.

---

**120. How would you design a rate limiter?**

```python
# Simple in-memory rate limiter using sliding window
from fastapi import Request
import time

rate_limit_store: dict[str, list[float]] = {}

@app.middleware("http")
async def rate_limit(request: Request, call_next):
    client_ip = request.client.host
    now = time.time()
    window = 60  # 60 seconds
    max_requests = 100

    timestamps = rate_limit_store.get(client_ip, [])
    timestamps = [t for t in timestamps if now - t < window]

    if len(timestamps) >= max_requests:
        return JSONResponse(status_code=429, content={"error": "Rate limit exceeded"})

    timestamps.append(now)
    rate_limit_store[client_ip] = timestamps
    return await call_next(request)
```

For production, use Redis with `INCR` + `EXPIRE` (token bucket or sliding window algorithm).

---

**121. How do you handle inter-service communication?**

**Synchronous:**
- REST (HTTP) — simple, widely understood
- gRPC — faster, strongly typed, uses protobuf

**Asynchronous:**
- Message queues (RabbitMQ, SQS) — point-to-point
- Event streaming (Kafka) — pub/sub, event sourcing
- Redis Pub/Sub — lightweight real-time

Choose sync for request-response patterns, async for fire-and-forget, event-driven workflows, and decoupling.

---

**122. Explain event-driven architecture.**

Services communicate by producing and consuming **events** rather than direct API calls.

```
User Service → publishes "user.created" event → Message Broker (Kafka/RabbitMQ)
                                                      ↓
                                         Email Service (sends welcome email)
                                         Analytics Service (tracks signup)
                                         Billing Service (creates account)
```

Benefits: loose coupling, scalability, resilience (services can process events at their own pace). Challenges: eventual consistency, debugging complexity, event ordering.

---

**123. How would you scale a FastAPI service horizontally?**

1. **Multiple workers** — Gunicorn with Uvicorn workers
2. **Multiple instances** — run several containers behind a load balancer
3. **Load balancer** — distribute traffic (Nginx, ALB, HAProxy)
4. **Stateless design** — no server-side sessions (use JWT, external cache)
5. **Database** — read replicas, connection pooling (PgBouncer)
6. **Caching** — Redis for hot data
7. **CDN** — for static assets
8. **Auto-scaling** — Kubernetes HPA or cloud auto-scaling groups

---

### Behavioral / Scenario

**124. Walk me through a project you built with Python/FastAPI.**

*Personalize this.* Structure: "I built [what] to solve [problem]. Tech stack was [stack]. Key challenges were [challenges]. I solved them by [solutions]. Results: [metrics/outcomes]."

---

**125. How do you approach debugging a production issue?**

1. **Check alerts/logs** — identify error patterns, timestamps, affected endpoints
2. **Reproduce** — try to recreate in staging with same data/conditions
3. **Narrow down** — use request IDs to trace through services
4. **Analyze** — read stack traces, check recent deployments, review DB metrics
5. **Fix** — hotfix if critical, otherwise PR with tests
6. **Postmortem** — document root cause, timeline, and prevention steps

---

**126. Describe a challenging bug you solved.**

*Personalize this.* Use the STAR method: **S**ituation (what was the context), **T**ask (what needed to be fixed), **A**ction (what you did), **R**esult (what was the outcome).

---

**127. How do you handle technical debt?**

- Track it (tickets/backlog), don't ignore it
- Allocate ~20% of sprint capacity for debt reduction
- Prioritize by impact: what slows the team down most?
- Refactor incrementally alongside feature work
- Write tests before refactoring to prevent regressions
- Document known issues and their workarounds

---

**128. How do you stay updated with Python ecosystem changes?**

- Follow Python release notes and PEPs
- Read blogs (Real Python, Python Weekly newsletter)
- Follow core maintainers on Twitter/Mastodon
- FastAPI / Pydantic changelogs
- Conference talks (PyCon, EuroPython)
- Build side projects to try new features
- Community: Reddit r/python, Discord servers
