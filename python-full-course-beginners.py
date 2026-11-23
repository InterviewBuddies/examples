"""
Python Full Course for Beginners — all code from the video
InterviewBuddies, "Python Full Course for Beginners — Learn Python in 1 Hour"
Run it with:  python3 python_full_course_beginners.py
"""

# --- First program / print() ---
print("Hello, Python!")
print("Hello, world!")
print("I am learning Python")
print(2 + 3)

# --- Variables ---
name = "Maya"
age = 25
print(name)
print(age)
age = 26
print(age)

# --- f-strings ---
print(f"My name is {name} and I am {age}.")

# --- Data types and type() ---
price = 9.99
is_student = True
print(type(age))
print(type(price))
print(type(name))
print(type(is_student))

# --- input() always returns a string ---
# name = input("What is your name? ")
# print(f"Hello, {name}!")
# age_text = input("How old are you? ")
# age = int(age_text)
# print(age + 1)

# --- Comments ---
# This is a comment
# Python ignores this line
name = "Maya"  # a name
print(name)

# --- Type conversion ---
whole = int("42")
price = float("3.5")
chopped = int(3.9)          # drops the decimal part, does not round
print(whole, price, chopped)

label = str(42)
print(label, bool(1), bool(0), bool(""), bool("hello"))

# int("twelve") raises ValueError — that is why conversion can fail.
age = int("25")
print(age + 1)              # 26

# --- Strings: indexing, slicing, len() ---
name = "Python"
print(name[0], name[-1], name[0:3], len(name))   # P n Pyt 6

# --- String methods ---
print("hello".upper())
print("HELLO".lower())
print("hello world".replace("world", "Python"))
print("hello" + " " + "world")

friend = "Maya"
years = 30
message = f"Hello, {friend}, you are {years} years old."
note = """Line one.
Line two."""
print(message)
print(note)

# --- Comparison and logical operators ---
print(5 > 3, 5 == 5, 5 != 4, 10 >= 10, 2 < 1)
print((5 > 3) and (2 < 4))
print((5 < 3) or (2 < 4))
print(not (5 > 3))

# --- if / elif / else: grading ---
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "Keep practising"
print(grade)                # B

# --- Discount decision ---
total = 100
is_member = True
if is_member and total >= 50:
    final_price = total * 0.9
else:
    final_price = total
print(final_price)          # 90.0

# --- Mini project: Calculator ---
def calculate(first, second, op):
    if op == "+":
        return first + second
    elif op == "-":
        return first - second
    elif op == "*":
        return first * second
    elif op == "/":
        if second == 0:
            return "Cannot divide by zero"
        return first / second
    else:
        return "Unknown operation"

print(calculate(12, 4, "+"))   # 16
print(calculate(12, 4, "-"))   # 8
print(calculate(12, 4, "*"))   # 48
print(calculate(12, 4, "/"))   # 3.0
print(calculate(12, 0, "/"))   # Cannot divide by zero

# To run it interactively, uncomment:
# first = float(input("First number: "))
# op = input("Operation: ")
# second = float(input("Second number: "))
# print("Answer:", calculate(first, second, op))

# --- Loops ---
for i in range(5):
    print(i)                # 0 1 2 3 4
print(list(range(1, 6)))    # [1, 2, 3, 4, 5]
print(list(range(0, 10, 2)))  # [0, 2, 4, 6, 8]

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

count = 3
while count > 0:
    print(count)
    count = count - 1
print("Blast off!")

# --- break and continue ---
for number in range(1, 6):
    if number == 3:
        continue
    if number == 5:
        break
    print(number)           # 1, 2, 4

# --- Lists ---
scores = [85, 90, 78]
print(scores[0])
print(scores[1:3])
scores.append(95)
print(scores, len(scores))

# --- Tuples and sets ---
point = (3, 4)
print(point[0])
# point[0] = 9   # TypeError: tuples are immutable
colors = {"red", "blue", "red"}
print(colors, len(colors))  # 2 — sets remove duplicates

# --- Dictionaries ---
prices = {"apple": 2, "bread": 3}
print(prices["apple"])
prices["milk"] = 4
print(prices)

contact = {"name": "Maya", "city": "Austin", "years": 7}
print(contact["name"], "from", contact["city"])

# --- Functions ---
def greet(name):
    print("Hello, " + name + "!")

greet("Maya")
greet("Leo")

def add(a, b):
    return a + b

total = add(3, 4)
print(total)                # 7
print(add(10, 20))          # 30

# --- Scope ---
message = "I live outside"

def show_message():
    note = "I live inside"
    print(message)
    print(note)

show_message()
print(message)
# print(note)   # NameError: note only exists inside the function

# --- Mini project: Guess the Number ---
import random

def play_guess_the_number():
    secret = random.randint(1, 10)
    count = 0
    while True:
        guess = int(input("Guess a number from 1 to 10: "))
        count = count + 1
        if guess == secret:
            print("You got it in", count, "guesses!")
            break
        elif guess < secret:
            print("Too low.")
        else:
            print("Too high.")

# To play, uncomment:
# play_guess_the_number()
