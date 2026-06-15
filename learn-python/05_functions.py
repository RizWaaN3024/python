# ==========================================================================
#  LESSON 05 — Functions
#  Run me:   python3 learn-python/05_functions.py
# ==========================================================================
#
# Functions in Python = methods in Java, minus the ceremony.
#   Java:    public int add(int a, int b) { return a + b; }
#   Python:  def add(a, b): return a + b
#
# No access modifiers, no return-type keyword, no class required. Just `def`.
# This lesson also introduces TYPE HINTS — the single most important thing
# for FastAPI, because FastAPI reads them to validate and document your API.

# ==========================================================================
#  1) BASICS — def, parameters, return
# ==========================================================================
def add(a, b):
    return a + b

print(add(2, 3))           # 5
print(add("foo", "bar"))   # 'foobar'  -> no types declared, so it just works

# A function with no `return` gives back None automatically:
def greet(name):
    print(f"Hello, {name}")

result = greet("Rizwaan")  # prints, but returns nothing
print(result)              # None

# ==========================================================================
#  2) DOCSTRINGS — the triple-quoted description right under `def`
# ==========================================================================
def area(width, height):
    """Return the area of a rectangle."""   # this is the docstring
    return width * height

print(area(3, 4))          # 12
print(area.__doc__)        # 'Return the area of a rectangle.'
# Tools, IDEs, and FastAPI's auto-docs all read docstrings. Write them.

# ==========================================================================
#  3) DEFAULT ARGUMENTS — give a parameter a fallback value
# ==========================================================================
# Java needs method overloading for this; Python just uses defaults.
def power(base, exponent=2):       # exponent defaults to 2 if not passed
    return base ** exponent

print(power(5))            # 25   -> uses default exponent=2
print(power(5, 3))         # 125  -> overrides it

def make_user(name, role="viewer", active=True):
    return {"name": name, "role": role, "active": active}

print(make_user("Sara"))                      # role=viewer, active=True
print(make_user("Omar", "admin"))             # role overridden
print(make_user("Rizwaan", active=False))     # skip role, set active by NAME

# ==========================================================================
#  4) KEYWORD ARGUMENTS — pass by name, in any order
# ==========================================================================
# Positional: order matters.  Keyword: name matters, order doesn't.
print(make_user(role="editor", name="Lina"))  # named -> order is irrelevant
# Rule: positional args must come BEFORE keyword args in a call.

# ==========================================================================
#  5) *args and **kwargs — accept ANY number of arguments
# ==========================================================================
# *args  -> collects extra POSITIONAL args into a TUPLE
def total(*numbers):               # call with any count: total(1,2,3,4)
    return sum(numbers)            # `numbers` is a tuple here
print(total(1, 2, 3))      # 6
print(total(10, 20))       # 30
print(total())             # 0

# **kwargs -> collects extra KEYWORD args into a DICT
def build_profile(**fields):       # call with any named pairs
    return fields                  # `fields` is a dict
print(build_profile(name="Sara", age=30, city="Dubai"))
# {'name': 'Sara', 'age': 30, 'city': 'Dubai'}

# You can mix them. Conventional order: positional, *args, defaults, **kwargs.
def describe(label, *tags, sep=", ", **meta):
    return f"{label}: {sep.join(tags)} | meta={meta}"
print(describe("post", "python", "api", author="Riz", year=2026))
# 'post: python, api | meta={'author': 'Riz', 'year': 2026}'

# The reverse — UNPACKING a list/dict INTO a call with * and **:
nums = [1, 2, 3]
print(total(*nums))                # same as total(1, 2, 3) -> 6
opts = {"name": "Omar", "role": "admin"}
print(make_user(**opts))           # same as make_user(name="Omar", role="admin")

# ==========================================================================
#  6) RETURNING MULTIPLE VALUES (via tuple, from Lesson 03)
# ==========================================================================
def min_max(values):
    return min(values), max(values)        # returns a tuple

low, high = min_max([4, 9, 1, 7])          # unpack it
print(low, high)           # 1 9

# ==========================================================================
#  7) TYPE HINTS — *** the bridge to FastAPI ***
# ==========================================================================
# Hints document the expected types. Python does NOT enforce them at runtime
# (it won't crash on a wrong type), but your IDE, type-checkers, and FastAPI
# all use them. In FastAPI, a hint like `user_id: int` AUTOMATICALLY validates
# and converts the incoming request. So learn to write them now.
#
# Syntax:   def name(param: TYPE, ...) -> RETURN_TYPE:
def add_typed(a: int, b: int) -> int:
    return a + b

def greet_typed(name: str, excited: bool = False) -> str:
    return f"Hi {name}!" if excited else f"Hi {name}"

print(add_typed(2, 3))             # 5
print(greet_typed("Sara", True))   # 'Hi Sara!'

# Hints for collections (from the `typing` module on Python 3.9):
from typing import Optional

def average(numbers: list[float]) -> float:        # a list of floats in, float out
    return sum(numbers) / len(numbers)

def find_user(user_id: int) -> Optional[dict]:     # returns a dict OR None
    users = {1: {"name": "Sara"}, 2: {"name": "Omar"}}
    return users.get(user_id)                      # None if not found

print(average([10.0, 20.0, 30.0]))   # 20.0
print(find_user(1))                   # {'name': 'Sara'}
print(find_user(99))                  # None
# `Optional[dict]` == "a dict or None". On Python 3.10+ you can write `dict | None`.
# `list[float]` == "a list whose items are floats". These exact hints power FastAPI.

# ==========================================================================
#  8) TWO GOTCHAS worth knowing now
# ==========================================================================
# (a) Scope: a function can READ outer variables, but assigning makes a new
#     LOCAL one unless you say `global` (rarely needed — prefer passing args).
counter = 0
def bad_increment():
    # counter = counter + 1   # would ERROR: counter treated as local
    pass

# (b) THE MUTABLE DEFAULT TRAP — never use [] or {} as a default value.
def add_item_BAD(item, basket=[]):     # BUG: the SAME list is reused every call!
    basket.append(item)
    return basket
print(add_item_BAD("a"))   # ['a']
print(add_item_BAD("b"))   # ['a', 'b']  <- surprise! 'a' is still there

def add_item_GOOD(item, basket=None):  # FIX: default None, create inside
    if basket is None:
        basket = []
    basket.append(item)
    return basket
print(add_item_GOOD("a"))  # ['a']
print(add_item_GOOD("b"))  # ['b']  <- correct, fresh list each time

# ==========================================================================
#  9) LAMBDAS — tiny anonymous one-line functions (like Java lambdas)
# ==========================================================================
# Mostly used as a `key=` for sorting. Syntax:  lambda args: expression
square = lambda x: x * x           # rarely assigned like this, but legal
print(square(5))           # 25

people = [{"name": "Sara", "age": 30}, {"name": "Omar", "age": 25}]
people.sort(key=lambda p: p["age"])    # sort the list of dicts BY age
print(people)              # Omar (25) first, then Sara (30)
oldest = max(people, key=lambda p: p["age"])
print(oldest["name"])      # 'Sara'

# ==========================================================================
#  EXERCISES — write your answers below each, then run the file.
# ==========================================================================

# 1) Write a typed function `is_even(n: int) -> bool` that returns True if n
#    is even. Print is_even(4) and is_even(7).
def is_even(n: int) -> bool:
    if n % 2 == 0:
        return True
    return False
print(is_even(4))

# 2) Write `greet(name: str, greeting: str = "Hello") -> str` that returns
#    e.g. "Hello, Sara" — but "Hi, Omar" when called with greeting="Hi".
#    Print both cases.
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}"
print(greet("Sara")) 

# 3) Write `apply_discount(price: float, percent: float = 10.0) -> float`
#    that returns the price after the discount.
#    apply_discount(200) -> 180.0 ;  apply_discount(200, 25) -> 150.0
def apply_discount(price: float, percent: float = 10.0) -> float:
    discount_price = price - (price * percent / 100)
    return discount_price
print(apply_discount(200))
print(apply_discount(200, 25))

# 4) Write `summarize(*numbers) -> dict` that accepts any count of numbers and
#    returns {"count": ..., "sum": ..., "max": ..., "min": ...}.
#    Test: summarize(3, 7, 2, 9) -> {'count': 4, 'sum': 21, 'max': 9, 'min': 2}
#    (Edge: decide what to do if called with NO numbers — your choice.)
def summarize(*numbers) -> dict:
    count = len(numbers)
    sum = sum(numbers)
    max = max(numbers)
    min = min(numbers)
    return {"count": count, "sum": sum, "max": max, "min": min}
print(summarize(3, 7, 2, 9))
# 5) Given this list, sort it by price (cheapest first) using sort(key=lambda...)
#    and also find the most expensive product's name.
# products = [
#     {"name": "Keyboard", "price": 40},
#     {"name": "Monitor",  "price": 300},
#     {"name": "Mouse",    "price": 25},
# ]
products = [
    {"name": "Keyboard", "price": 40},
    {"name": "Monitor", "price": 300},
    {"name": "Mouse", "price": 25},
]
products.sort(key= lambda p: p["price"])
print(products)
most_expensive = max(products, key= lambda p: p["price"])
print(most_expensive["name"])

# 6) Predict, then check — WHY does this print what it prints?
# def f(x, items=[]):
#     items.append(x)
#     return items
# print(f(1))
# print(f(2))
