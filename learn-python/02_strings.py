# ==========================================================================
#  LESSON 02 — Strings & f-strings
#  Run me:   python3 learn-python/02_strings.py
# ==========================================================================
#
# In Java a String is an object with methods (.length(), .substring()...).
# In Python a str is too — but the methods are cleaner and there's no `new`.
# A string is also a SEQUENCE of characters, so you can index & slice it
# like a list. That's the big new idea in this lesson.

# ----- Quotes: single or double, your choice (identical) -------------------
a = 'hello'
b = "hello"
print(a == b)            # True — no difference. Pick one style and be consistent.

# Use the other quote type to include a quote without escaping:
print("It's a string")   # easier than 'It\'s a string'
print('She said "hi"')

# ----- Triple quotes = multi-line strings (and docstrings, later) ----------
paragraph = """Line one
Line two
Line three"""
print(paragraph)

# ==========================================================================
#  INDEXING & SLICING — the most important new concept here
# ==========================================================================
# Strings are 0-indexed sequences. You grab characters by position with [].
word = "Python"
#        P  y  t  h  o  n
#        0  1  2  3  4  5     <- normal indexes
#       -6 -5 -4 -3 -2 -1     <- negative indexes count from the END

print(word[0])     # 'P'  -> first character
print(word[5])     # 'n'  -> sixth character
print(word[-1])    # 'n'  -> LAST character (no word.length()-1 needed!)
print(word[-2])    # 'o'  -> second from last

# SLICING:  word[start:stop]  -> from start UP TO but NOT including stop
print(word[0:3])   # 'Pyt'   characters 0,1,2
print(word[2:5])   # 'tho'   characters 2,3,4
print(word[:3])    # 'Pyt'   omit start -> from the beginning
print(word[3:])    # 'hon'   omit stop  -> to the end
print(word[:])     # 'Python' a full copy
print(word[-3:])   # 'hon'   last 3 characters
print(word[::-1])  # 'nohtyP' reversed! (step of -1) — a famous Python trick

# Strings are IMMUTABLE — you can't change a character in place.
# word[0] = "J"   # <- this would be a TypeError. Build a NEW string instead:
new_word = "J" + word[1:]
print(new_word)    # 'Jython'

# ----- len() = how long (Java's .length(), PHP's strlen) -------------------
print(len(word))   # 6

# ==========================================================================
#  COMMON STRING METHODS — you'll use these constantly in API code
# ==========================================================================
email = "  Rizwaan.Ansari@Example.COM  "

print(email.strip())              # remove leading/trailing whitespace (trim)
print(email.strip().lower())      # methods chain left-to-right
print(email.strip().upper())
print("hello world".title())      # 'Hello World'
print("hello".capitalize())       # 'Hello'

text = "the quick brown fox"
print(text.replace("quick", "slow"))   # 'the slow brown fox'
print(text.startswith("the"))          # True
print(text.endswith("fox"))            # True
print("fox" in text)                   # True  -> substring check (like contains)
print(text.find("brown"))              # 10    -> index where it starts (-1 if absent)

# split() turns a string INTO a list; join() turns a list INTO a string.
csv = "apple,banana,cherry"
parts = csv.split(",")            # ['apple', 'banana', 'cherry']
print(parts)
print(parts[1])                   # 'banana'
print(" | ".join(parts))          # 'apple | banana | cherry'
print("a b c".split())            # split on any whitespace -> ['a','b','c']

# Validation helpers (handy for checking user input in APIs):
print("12345".isdigit())          # True
print("abc123".isalnum())         # True
print("   ".isspace())            # True

# ==========================================================================
#  f-STRINGS IN DEPTH — formatting numbers, padding, etc.
# ==========================================================================
name = "Rizwaan"
score = 92.45678
qty = 7

print(f"Hi {name}, your score is {score}")
print(f"Rounded to 2 decimals: {score:.2f}")     # 92.46   -> .2f = 2 decimal places
print(f"As a percentage: {score:.1f}%")          # 92.5%
print(f"Padded number: {qty:03d}")               # 007     -> width 3, zero-padded
print(f"Aligned: |{name:>10}|")                  # right-align in 10 spaces
print(f"Aligned: |{name:<10}|")                  # left-align
print(f"Aligned: |{name:^10}|")                  # center
print(f"Math inside: {qty * 2 = }")              # debug form -> 'qty * 2 = 14'

# Big numbers with thousands separators:
print(f"{1234567:,}")                            # 1,234,567

# ==========================================================================
#  EXERCISES — write your answers below each, then run the file.
# ==========================================================================

# 1) Given:  full_name = "Rizwaan Ansari"
#    Using slicing and/or methods, print the first name and last name on
#    separate lines. (Hint: .split(" ") gives you a list.)
full_name = "Rizwaan Ansari"
parts = full_name.split()
print(parts[0])
print(parts[1])

# 2) Given a messy email:  raw = "  JOHN.DOE@GMAIL.COM  "
#    Produce a clean, normalized email and print it. Expected: 'john.doe@gmail.com'
raw = " JOHN.DOE@GMAIL.COM "
clean = raw.strip().lower()
print(clean)

# 3) Given:  price = 49.5
#    Print exactly:  "Price: $49.50"   (two decimal places, dollar sign)
price = 49.5
print(f"Price: ${price:.2f}")

# 4) Given:  sentence = "python is awesome"
#    Print it Title Cased AND reversed-by-word order so it reads:
#    "Awesome Is Python"
#    (Hint: split into words, reverse the list with [::-1], join back, title())
sentence = "python is awesome"
words = sentence.split()
words = words[::-1]
print(" ".join(words).title())

# 5) Predict, then check:
#    s = "backend"
#    print(s[0], s[-1], s[1:4], s[::-1], len(s))
# It will print b, d, ack, 7