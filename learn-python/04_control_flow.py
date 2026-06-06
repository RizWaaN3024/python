# ==========================================================================
#  LESSON 04 — Control Flow + Comprehensions
#  Run me:   python3 learn-python/04_control_flow.py
# ==========================================================================
#
# Two halves:
#   A) if / for / while — same ideas as Java/PHP, different syntax (no braces!)
#   B) comprehensions   — Python's signature feature for transforming data.
#                         This is what made your Exercise 4 one-liner work.

# ==========================================================================
#  A1) IF / ELIF / ELSE
# ==========================================================================
# Java:  if (x > 0) { ... } else if (...) { ... } else { ... }
# Python: no parentheses, no braces. A COLON ends the condition, and the
#         indented block below it is the body. "else if" is spelled "elif".
score = 82

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(f"Score {score} -> grade {grade}")

# Comparison & logical operators:
#   ==  !=  <  >  <=  >=        (same as Java)
#   and   or   not              (Python words, NOT && || !)
age = 25
has_ticket = True
if age >= 18 and has_ticket:
    print("Allowed in")
if not has_ticket:
    print("No ticket")

# Chained comparisons (Python lets you write math-style ranges):
x = 5
if 0 < x < 10:                 # means (0 < x) and (x < 10) — can't do this in Java
    print("x is between 0 and 10")

# ----- TRUTHINESS: every value is either "truthy" or "falsy" ---------------
# FALSY values:  False, None, 0, 0.0, ""  (empty string), []  (empty list),
#                {} (empty dict), () (empty tuple), set()  -> all act as False.
# EVERYTHING ELSE is truthy.
items = []
if items:                      # idiomatic: "if the list is non-empty"
    print("has items")
else:
    print("list is empty")     # this runs — empty list is falsy

name = ""
if not name:                   # idiomatic: "if name is empty/missing"
    print("name is blank")

# This replaces Java's  if (list != null && !list.isEmpty()).
# In Python you usually just write:  if items:

# ----- Ternary (one-line if/else) ------------------------------------------
# Java:   String label = (age >= 18) ? "adult" : "minor";
# Python: VALUE_IF_TRUE if CONDITION else VALUE_IF_FALSE
label = "adult" if age >= 18 else "minor"
print(label)

# ==========================================================================
#  A2) FOR LOOPS — Python's for is a "for-each", always.
# ==========================================================================
# There is NO  for (int i = 0; i < n; i++)  in Python. You loop over a
# sequence directly (like Java's enhanced for / PHP foreach).
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Need numbers 0..n-1? Use range():
for i in range(5):             # 0, 1, 2, 3, 4  (stop is EXCLUSIVE)
    print(i, end=" ")
print()                        # range(start, stop, step):
for i in range(2, 11, 2):      # 2, 4, 6, 8, 10
    print(i, end=" ")
print()

# Need the INDEX while looping? Use enumerate() (don't do range(len(...))):
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
for index, fruit in enumerate(fruits, start=1):   # start counting at 1
    print(f"#{index} {fruit}")

# Loop two lists together with zip():
names = ["Sara", "Omar", "Rizwaan"]
totals = [250, 125, 600]
for name, total in zip(names, totals):
    print(f"{name} spent {total}")

# Loop a dict (recall from Lesson 03):
prices = {"apple": 3, "banana": 1, "cherry": 5}
for item, price in prices.items():
    print(f"{item}: ${price}")

# ==========================================================================
#  A3) WHILE, BREAK, CONTINUE  (same semantics as Java/PHP)
# ==========================================================================
n = 3
while n > 0:
    print(f"countdown {n}")
    n -= 1                      # Python has NO  n--  — use  n -= 1

for i in range(10):
    if i == 3:
        continue               # skip just this iteration
    if i == 6:
        break                  # stop the loop entirely
    print("i =", i)

# ==========================================================================
#  B) COMPREHENSIONS  — the heart of this lesson
# ==========================================================================
# A comprehension builds a NEW list/dict/set from an existing iterable in ONE
# line. It replaces the "make empty list, for-loop, append" pattern.

# THE LONG WAY (what you'd write in Java):
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)                 # [1, 4, 9, 16, 25]

# THE PYTHON WAY — a list comprehension:
squares = [n * n for n in range(1, 6)]
print(squares)                 # [1, 4, 9, 16, 25]
# Read it as:  [ EXPRESSION  for ITEM in ITERABLE ]
#              "give me n*n, for each n in 1..5"

# With a FILTER (an if at the end):
evens = [n for n in range(10) if n % 2 == 0]
print(evens)                   # [0, 2, 4, 6, 8]
#   [ EXPRESSION  for ITEM in ITERABLE  if CONDITION ]
odds = [n for n in range(10) if n % 2 != 0]
print(odds)                    # [1, 3, 5, 7, 9]

# Transform strings:
words = ["api", "flask", "fastapi"]
upper = [w.upper() for w in words]
print(upper)                   # ['API', 'FLASK', 'FASTAPI']
lengths = [len(w) for w in words]
print(lengths)                 # [3, 5, 7]
lower = [w.lower() for w in words]
print(lower)

# Pull one field out of a list of dicts (you do this CONSTANTLY in APIs):
users = [
    {"id": 1, "name": "Sara",    "active": True},
    {"id": 2, "name": "Omar",    "active": False},
    {"id": 3, "name": "Rizwaan", "active": True},
]
all_names = [u["name"] for u in users]
print(all_names)               # ['Sara', 'Omar', 'Rizwaan']

# Filter + extract together: names of only the ACTIVE users:
active_names = [u["name"] for u in users if u["active"]]
print(active_names)            # ['Sara', 'Rizwaan']
inactive_users = [u["name"] for u in users if not u["active"]]
print(inactive_users)          # ['Omar']

# ----- DICT comprehension: build a dict in one line ------------------------
# { KEY: VALUE  for ITEM in ITERABLE }
name_by_id = {u["id"]: u["name"] for u in users}
print(name_by_id)              # {1: 'Sara', 2: 'Omar', 3: 'Rizwaan'}  (a lookup table!)
name_with_status = {u["name"]: u["active"] for u in users}
print(name_with_status)        # {'Sara': True, 'Omar': False, 'Rizwaan': True}

squared_map = {n: n * n for n in range(1, 5)}
print(squared_map)             # {1: 1, 2: 4, 3: 9, 4: 16}

# ----- SET comprehension (this is your Exercise 4 from Lesson 03) ----------
raw_tags = ["api", "Api", "API", "flask"]
unique_tags = {t.lower() for t in raw_tags}    # curly braces, no key:value
print(unique_tags)             # {'api', 'flask'}

# ----- Generator expression: like a list comp but LAZY (memory-friendly) ---
# Same syntax with ( ) instead of [ ]. Great inside sum()/max()/any()/all().
total = sum(u["id"] for u in users)            # no [ ] needed inside a call
print(total)                   # 6
any_inactive = any(not u["active"] for u in users)
print(any_inactive)            # True
all_active = all(u["active"] for u in users)
print(all_active)              # False

# ==========================================================================
#  EXERCISES — write your answers below each, then run the file.
# ==========================================================================

# 1) Given:  temps = [12, 45, 33, 8, 50, 21]
#    Use a list comprehension to make a list of only the temps >= 30.
#    Expected: [45, 33, 50]
temps = [12, 45, 33, 8, 50, 21]
filtered_temps = [temp for temp in temps if temp >= 30]
print(f"Filtered Temps: {filtered_temps}")

# 2) Given:  prices = [100, 250, 80, 999, 40]
#    Use a comprehension to apply a 10% discount to EACH price (multiply by 0.9).
#    Expected: [90.0, 225.0, 72.0, 899.1, 36.0]
prices = [100, 250, 80, 999, 40]
discounted_prices = [price * 0.9 for price in prices]
print(f"Discounted Prices: {discounted_prices}")

# 3) Write a function grade(score) that returns "A"/"B"/"C"/"F" using if/elif,
#    then print the grade for each score in [95, 83, 71, 40] using a for loop.
# def grade(score):
#     ...
def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"
scores = [95, 83, 71, 40]
grades = [grade(score) for score in scores]
print(f"Grades: {grades}")

# 4) Given the products list below:
#    a) print the name of every product that is in stock
#    b) build a dict mapping product name -> price, for IN-STOCK items only
# products = [
#     {"name": "Keyboard", "price": 40,  "in_stock": True},
#     {"name": "Mouse",    "price": 25,  "in_stock": False},
#     {"name": "Monitor",  "price": 300, "in_stock": True},
# ]
#    Expected (a): ['Keyboard', 'Monitor']
#    Expected (b): {'Keyboard': 40, 'Monitor': 300}
products = [
    {"name": "Keyboard", "price": 40, "in_stock": True},
    {"name": "Mouse",    "price": 25, "in_stock": False},
    {"name": "Monitor",  "price": 300, "in_stock": True},
]
products_in_stock = [product["name"] for product in products if product["in_stock"]]
print(f"Products in stock: {products_in_stock}")

products_in_stock_with_name = {product["name"]: product["price"] for product in products if product["in_stock"]}
print(f"Products in stock with name: {products_in_stock_with_name}")

# 5) Predict, then check:
#    nums = [1, 2, 3, 4, 5, 6]
#    print([n*2 for n in nums if n % 2 == 0])
#    print(sum(n for n in nums if n > 3))
