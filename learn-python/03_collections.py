# ==========================================================================
#  LESSON 03 — Collections: list, dict, tuple, set
#  Run me:   python3 learn-python/03_collections.py
# ==========================================================================
#
# THIS IS THE MOST IMPORTANT LANGUAGE LESSON. Every JSON request/response in
# Flask & FastAPI is built from these four types. JSON maps almost 1:1:
#     JSON array  {[ ... ]}   <->  Python list
#     JSON object {{ ... }}   <->  Python dict
#
# Quick map from what you know:
#     Java ArrayList / PHP indexed array        -> list   [ ]
#     Java HashMap  / PHP associative array     -> dict   { }
#     Java immutable fixed record / no real PHP -> tuple  ( )
#     Java HashSet  / PHP no native             -> set    { } (no keys)

# ==========================================================================
#  1) LIST  — ordered, changeable, allows duplicates.  Your workhorse.
# ==========================================================================
fruits = ["apple", "banana", "cherry"]
print(fruits)
print(fruits[0])          # 'apple'        same [ ] indexing & slicing as strings
print(fruits[-1])         # 'cherry'       last item
print(fruits[0:2])        # ['apple', 'banana']  slicing works on lists too
print(len(fruits))        # 3

# Lists are MUTABLE (unlike strings) — you can change them in place:
fruits[1] = "blueberry"           # replace by index
fruits.append("date")             # add to the END (Java's add / PHP's [])
fruits.insert(0, "avocado")       # insert at a position
print(fruits)

removed = fruits.pop()            # remove & return LAST item  -> 'date'
print("popped:", removed)
fruits.remove("apple")            # remove by VALUE (first match)
print(fruits)

# A list can hold mixed types (but usually you keep them uniform):
mixed = [1, "two", 3.0, True, None]
print(mixed)

# Useful list operations:
nums = [5, 3, 8, 1, 9, 3]
print(len(nums))                  # 6
print(sum(nums))                  # 29
print(min(nums), max(nums))       # 1 9
print(sorted(nums))               # [1, 3, 3, 5, 8, 9]  -> returns a NEW sorted list
print(nums)                       # unchanged: [5, 3, 8, 1, 9, 3]
nums.sort()                       # sorts IN PLACE (returns None!)
print(nums)                       # [1, 3, 3, 5, 8, 9]
print(3 in nums)                  # True  -> membership test
print(nums.count(3))              # 2     -> how many 3s

# ==========================================================================
#  2) DICT  — key/value pairs. THE most important type for API work.
# ==========================================================================
# This is exactly a JSON object. Keys are usually strings; values anything.
user = {
    "id": 1,
    "name": "Rizwaan",
    "email": "rizwaan@example.com",
    "is_active": True,
    "roles": ["admin", "editor"],     # value can be a list
}

# Access by KEY (not index):
print(user["name"])               # 'Rizwaan'
print(user["roles"])              # ['admin', 'editor']
print(user["roles"][0])           # 'admin'  -> drill into nested data

# .get() is SAFER — returns None (or a default) instead of crashing if missing:
print(user.get("name"))           # 'Rizwaan'
print(user.get("phone"))          # None      -> no KeyError
print(user.get("phone", "N/A"))   # 'N/A'     -> supply a default
# user["phone"]                   # <- this WOULD raise KeyError. Use .get() when unsure.

# Add / update / delete:
user["age"] = 30                  # add a new key
user["name"] = "Rizwaan A."       # update existing
del user["is_active"]             # remove a key
print(user)

# Looping over a dict:
print("--- keys ---")
for key in user:                  # iterating a dict gives you its KEYS
    print(key)
print("--- key + value ---")
for key, value in user.items():   # .items() gives (key, value) pairs
    print(f"{key} = {value}")
print(list(user.keys()))          # all keys as a list
print(list(user.values()))        # all values as a list
print("email" in user)            # True -> 'in' checks KEYS

# ==========================================================================
#  3) TUPLE — like a list, but IMMUTABLE (can't change after creation).
# ==========================================================================
# Use for fixed groups of values: coordinates, RGB colors, a DB row, etc.
point = (10, 20)
print(point[0], point[1])         # 10 20  -> index like a list
# point[0] = 5                    # <- TypeError: tuples can't be changed

# Tuples shine for "unpacking" — assign multiple variables at once:
x, y = point                      # x=10, y=20
print(x, y)
a, b = b_and_a = 1, 2             # parentheses optional: this is a tuple too
print(a, b)

# Swap variables with NO temp variable (very Pythonic):
a, b = b, a
print(a, b)                       # 2 1

# Functions often return tuples to give back multiple values:
def min_max(values):
    return min(values), max(values)   # returns a tuple
lo, hi = min_max([4, 9, 1, 7])
print(lo, hi)                     # 1 9

# ==========================================================================
#  4) SET — unordered, NO duplicates. Great for uniqueness & membership.
# ==========================================================================
tags = {"python", "api", "python", "flask"}
print(tags)                       # duplicates removed -> {'python', 'api', 'flask'}
tags.add("fastapi")
tags.discard("flask")
print("api" in tags)              # True  -> membership test is very fast

# Deduplicate a list instantly by converting to a set and back:
dupes = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(dupes))
print(unique)                     # [1, 2, 3, 4] (order not guaranteed)

# Set math (like Java Set operations):
a_set = {1, 2, 3, 4}
b_set = {3, 4, 5, 6}
print(a_set & b_set)              # {3, 4}        intersection (in both)
print(a_set | b_set)              # {1,2,3,4,5,6} union (in either)
print(a_set - b_set)              # {1, 2}        difference (in a, not b)

# ==========================================================================
#  5) NESTING — real API data looks like this (list of dicts)
# ==========================================================================
users = [
    {"id": 1, "name": "Rizwaan", "roles": ["admin"]},
    {"id": 2, "name": "Sara",    "roles": ["editor", "viewer"]},
    {"id": 3, "name": "Omar",    "roles": ["viewer"]},
]
print(users[1]["name"])           # 'Sara'
print(users[1]["roles"][0])       # 'editor'
for u in users:
    print(f"{u['id']}: {u['name']} ({', '.join(u['roles'])})")

# ==========================================================================
#  6) COPYING — a gotcha that bites Java/PHP devs too
# ==========================================================================
# Assignment does NOT copy — both names point to the SAME list:
original = [1, 2, 3]
alias = original
alias.append(99)
print(original)                   # [1, 2, 3, 99]  <- surprise! same object
# To get a real copy:
real_copy = original.copy()       # or list(original) or original[:]
real_copy.append(7)
print(original)                   # unchanged by real_copy

# ==========================================================================
#  EXERCISES — write your answers below each, then run the file.
# ==========================================================================

# 1) Start with:  scores = [70, 85, 90, 60, 95]
#    Print: the highest score, the lowest, the average (1 decimal place),
#    and a sorted list. Expected avg: 80.0
scores = [70, 85, 90, 60, 95]
highest = max(scores)
lowest = min(scores)
average = sum(scores) / len(scores)
sorted_scores = sorted(scores)
print(f"Highest: {highest}")
print(f"lowest: {lowest}")
print(f"Avg: {average:.1f}")
print(f"Sorted: {list(sorted_scores)}")

# 2) Build a dict `book` with keys: title, author, year, tags (a list of 2+ tags).
#    Then print one sentence using an f-string, e.g.:
#    "Clean Code by Robert Martin (2008) — tags: oop, craftsmanship"
#    (Hint: use ', '.join(book['tags']) for the tags part.)
book = {
    "title": "Clean Code",
    "author": "Robert Martin",
    "year": 2006,
    "tags": ["oop", "craftsmanship"]
}
print(f"{book['title']} by {book['author']} ({book['year']}) - tags: {','.join(book['tags'])}")

# 3) Given this list of order dicts, print the name and total of each order,
#    then print the GRAND TOTAL of all orders.
# orders = [
#     {"customer": "Sara",    "total": 250},
#     {"customer": "Omar",    "total": 125},
#     {"customer": "Rizwaan", "total": 600},
# ]
orders = [
    {"customer": "Sara", "total": 250},
    {"customer": "Omar", "total": 125},
    {"customer": "Rizwaan", "total": 600}
]
grand_total = 0
for order in orders:
    print(f"Name: {order['customer']} Total: {order['total']}")
    grand_total += order['total']

print(f"Grand Total: {grand_total}")

# 4) Given:  raw_tags = ["api", "Api", "API", "flask", "flask", "fastapi"]
#    These have case-duplicates. Produce a list of UNIQUE, lowercased tags.
#    (Hint: lowercase each first, then use set(); think about how.)
#    Expected (order may vary): ['api', 'flask', 'fastapi']

raw_tags = ["api", "Api", "API", "flask", "flask", "fastapi"]
clean_tags = list(set(tag.lower() for tag in raw_tags))
print(clean_tags)

# 5) Predict, then check:
#    d = {"a": 1, "b": 2}
#    print(d.get("a"), d.get("z"), d.get("z", 0), "a" in d, list(d.keys()))
