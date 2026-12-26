# slug: (key points, example)
NOTES = {
"print": (["print() displays output on the screen.", "Text (a string) goes inside single or double quotes.", "Separate several values with commas."],
"""print("Welcome")
print("Age:", 20)
print("A", "B", sep="-")"""),
"variables": (["A variable is created when you assign a value with =.", "Names are case sensitive and cannot start with a digit.", "The same name can later hold a different type."],
"""name = "Priya"
x, y = 1, 2
print(name, x + y)"""),
"types": (["int is a whole number and float is a decimal.", "str is text and bool is True or False.", "Convert with int(), float() and str()."],
"""a = int("5")
b = float(2)
print(a, b, type(a))"""),
"operators": (["Arithmetic: + - * / // % **", "Comparison: == != > < >= <=", "Logical: and, or, not"],
"""print(7 / 2, 7 // 2, 2 ** 3)
print(5 > 3 and 2 == 2)"""),
"strings": (["Indexing starts at 0 and -1 is the last character.", "Strings cannot be changed; methods return new strings.", "f-strings put values inside text."],
"""s = "Python"
print(s[0], s[-1], s[0:3])
print(f"I love {s.upper()}")"""),
"conditions": (["if runs a block when the condition is True.", "elif checks another condition and else handles the rest.", "Indentation defines the block."],
"""mark = 75
if mark >= 90:
    print("A")
elif mark >= 50:
    print("Pass")
else:
    print("Fail")"""),
"loops": (["for goes through each item in a sequence.", "range(start, stop) excludes stop.", "break ends a loop and continue skips to the next turn."],
"""for n in range(1, 6):
    if n == 4:
        break
    print(n)"""),
"while": (["while repeats as long as the condition is True.", "Change something inside, or the loop never ends.", "Use it when you don't know the number of turns."],
"""total = 0
while total < 10:
    total += 4
print(total)"""),
"lists": (["Lists are ordered, changeable and allow duplicates.", "append() adds and remove() deletes an item.", "len() counts items and sort() orders them."],
"""fruits = ["mango", "apple"]
fruits.append("banana")
fruits.sort()
print(fruits, len(fruits))"""),
"tuples": (["Tuples use round brackets and cannot be changed.", "A one-item tuple needs a comma: (5,)", "You can unpack them into variables."],
"""point = (3, 4)
x, y = point
print(x, y, point[-1])"""),
"sets": (["Sets hold unique items with no fixed order.", "add() inserts an item.", "| joins sets and & finds common items."],
"""a = {1, 2, 3}
b = {3, 4}
print(a | b, a & b)"""),
"dicts": (["A dictionary stores key and value pairs.", "Keys are unique.", "get() avoids an error for a missing key."],
"""user = {"name": "Ravi", "age": 22}
user["city"] = "Chennai"
for key, value in user.items():
    print(key, value)
print(user.get("phone", "none"))"""),
"comprehensions": (["They build a list from another sequence.", "Form: [value for item in sequence]", "Add if at the end to filter."],
"""evens = [n for n in range(10) if n % 2 == 0]
print(evens)"""),
"functions": (["Define with def and call by name with brackets.", "Parameters receive the values you pass in.", "Without return, a function gives back None."],
"""def greet(name="friend"):
    return "Hello " + name

print(greet())
print(greet("Asha"))"""),
"arguments": (["Keyword arguments are passed by name.", "*args collects extra positional values as a tuple.", "**kwargs collects extra named values as a dictionary."],
"""def show(*args, **kwargs):
    print(args, kwargs)

show(1, 2, city="Pune")"""),
"lambda": (["A lambda has one expression and no name of its own.", "Form: lambda parameters: result", "Often used as a sort key."],
"""words = ["kiwi", "fig", "banana"]
words.sort(key=lambda w: len(w))
print(words)"""),
"classes": (["A class is a blueprint and an object is made from it.", "__init__ runs when an object is created.", "self refers to the current object."],
"""class Car:
    def __init__(self, brand):
        self.brand = brand

    def show(self):
        print("Car:", self.brand)

Car("Tata").show()"""),
"inheritance": (["Write class Child(Parent) to inherit.", "The child reuses the parent's methods.", "super() calls the parent's version."],
"""class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    pass

print(Student("Kavi").name)"""),
"overriding": (["The child defines a method with the parent's name.", "The child's version is used for child objects.", "super() can still run the parent's method."],
"""class Shape:
    def name(self):
        return "shape"

class Circle(Shape):
    def name(self):
        return "circle, a " + super().name()

print(Circle().name())"""),
"encapsulation": (["One underscore means internal by convention.", "Two underscores rename the attribute to avoid clashes.", "@property gives controlled read access."],
"""class User:
    def __init__(self):
        self.__pin = 1234

    def check(self, pin):
        return pin == self.__pin

print(User().check(1234))"""),
"exceptions": (["try holds risky code and except handles the error.", "finally always runs.", "raise creates your own error."],
"""try:
    number = int("abc")
except ValueError:
    print("Not a number")
finally:
    print("Done")"""),
"files": (["Modes: r read, w overwrite, a append.", "with closes the file automatically.", "In this editor, files exist only in the browser."],
"""with open("notes.txt", "w") as f:
    f.write("line 1")

with open("notes.txt") as f:
    print(f.read())"""),
"modules": (["A module is a file of reusable code.", "Use import name or from name import item.", "math, random and datetime come with Python."],
"""from math import ceil, floor
import random

print(ceil(4.2), floor(4.8))
print(random.randint(1, 6))"""),
"generators": (["A function with yield is a generator.", "It pauses after each value and resumes later.", "It saves memory for long sequences."],
"""def squares(n):
    for i in range(n):
        yield i * i

print(list(squares(4)))"""),
"decorators": (["A decorator takes a function and returns a new one.", "@name applies it above a function.", "Common uses are logging and permission checks."],
"""def shout(f):
    def wrap():
        return f().upper()
    return wrap

@shout
def hi():
    return "hi"

print(hi())"""),
}
