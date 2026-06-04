# ==========================================================================
#  LESSON 01 — Variables, Types, Operators
#  Run me:   python3 learn-python/01_variables.py
# ==========================================================================
#
# In Java you write:   String name = "Rizwaan";   int age = 30;
# In Python you write:  name = "Rizwaan"           age = 30
#
# Python is DYNAMICALLY typed: you don't declare a type. The variable just
# holds whatever you put in it, and the value itself knows its type.
# (It's still strongly typed though — "2" + 2 is an ERROR, not "22" like PHP.)

name = "Rizwaan"        # str   (string)
age = 30                # int   (whole number)
height = 1.75           # float (decimal number)
is_backend_dev = True   # bool  (note the capital T — True/False, not true/false)
nickname = None         # None  == Java's null / PHP's null

# print() is your System.out.println / echo
print("Hello,", name)

# ----- type() tells you the runtime type (like instanceof / gettype) -------
print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(height))     # <class 'float'>
print(type(is_backend_dev))  # <class 'bool'>

# ----- f-strings: the best way to build strings (like PHP "$name") ---------
# Put an `f` before the quote, then {expression} inside.
print(f"{name} is {age} years old and {height}m tall.")
print(f"Next year he will be {age + 1}.")   # you can put real code inside {}

# ----- Numbers & operators -------------------------------------------------
print(10 + 3)    # 13
print(10 - 3)    # 7
print(10 * 3)    # 30
print(10 / 3)    # 3.3333...  -> normal division ALWAYS gives a float
print(10 // 3)   # 3          -> floor division (integer result)
print(10 % 3)    # 1          -> modulo (remainder), same as Java/PHP
print(10 ** 3)   # 1000       -> exponent (10 to the power 3). No Math.pow needed.

# ----- Dynamic typing in action: a variable can change type ----------------
x = 5
print(type(x))   # int
x = "now I'm a string"
print(type(x))   # str
# (Just because you CAN doesn't mean you should — keep a variable one type.)

# ----- Strong typing: Python will NOT silently mix types -------------------
# Uncomment the next line and run — you'll get a TypeError. That's good!
# print("Age: " + age)        # ERROR: can't add str + int
print("Age: " + str(age))     # FIX: convert with str()  -> "Age: 30"
print(int("42") + 8)          # convert the other way too -> 50

# ----- Type conversion (casting) -------------------------------------------
print(int("100"))     # str -> int   : 100
print(float("3.14"))  # str -> float : 3.14
print(str(99))        # int -> str   : "99"
print(bool(0), bool(1), bool(""), bool("x"))  # False True False True

# ==========================================================================
#  EXERCISES — uncomment and make them work, then run the file again.
# ==========================================================================

# 1) Create a variable `language = "Python"` and print:
#    "I am learning Python"  using an f-string.
language = "Python"
print(f"I am learning {language}")

# 2) You have:  price = 100   tax_rate = 0.18
#    Print the total price including tax, formatted like:
#    "Total: 118.0"
# price = 100
# tax_rate = 0.18
# total = ???
# print(???)
price = 100
tax_rate = 0.18
total = float(price) * tax_rate + float(price)
print(f"Total: {total}")

# 3) This line is broken. Fix it so it prints "You have 3 messages":
# count = 3
# print("You have " + count + " messages")
count = 3
print(f"You have {count} messages")

# 4) Predict the output BEFORE running, then check:
#    print(7 // 2, 7 % 2, 2 ** 5)
