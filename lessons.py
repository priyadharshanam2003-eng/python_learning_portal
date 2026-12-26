import contextlib
import io

# (section, slug, title, explanation, task, starter code, solution)
DATA = [
("Basics","print","Print your first message","print() shows text. Put text inside quotes.","Print: Hello, Python",'print("Hi")','print("Hello, Python")'),
("Basics","variables","Variables","A variable is a name for a value.","Set age to 25 and print it.","age = 0\nprint(age)","print(25)"),
("Basics","types","Data types","Common types are int, float, str and bool. type() shows which.","Print the type of 3.5.","print(type(3))","print(type(3.5))"),
("Basics","operators","Operators","// divides without decimals, % gives the remainder, ** is power.","Print the remainder of 17 divided by 5.","print(17 // 5)","print(17 % 5)"),
("Basics","strings","Strings","Strings have methods such as upper() and slicing with [start:end].","Print PYTHON using name.",'name = "python"\nprint(name)','print("PYTHON")'),
("Control flow","conditions","If, elif, else","Run code only when a condition is true.","Print Pass if mark is 50 or more.",'mark = 70\nif mark > 90:\n    print("Pass")','print("Pass")'),
("Control flow","loops","Python loops for beginners","for repeats code. range(1, 4) gives 1, 2, 3.","Print 1 to 5, one per line.","for i in range(1, 4):\n    print(i)","for i in range(1, 6):\n    print(i)"),
("Control flow","while","While loop","while repeats as long as its condition is true.","Count down 3, 2, 1.","n = 3\nwhile n > 3:\n    print(n)\n    n -= 1","print(3, 2, 1, sep='\\n')"),
("Data structures","lists","Lists","A list holds items in order and can change.","Add 4 to the list and print it.","nums = [1, 2, 3]\nprint(nums)","print([1, 2, 3, 4])"),
("Data structures","tuples","Tuples","A tuple is like a list but cannot change.","Print the last item.",'t = ("a", "b", "c")\nprint(t[0])','print("c")'),
("Data structures","sets","Sets","A set keeps only unique items.","Print how many unique numbers there are.","nums = [1, 1, 2, 3, 3]\nprint(len(nums))","print(3)"),
("Data structures","dicts","Dictionaries","A dictionary maps keys to values.","Print Asha's score.",'scores = {"Asha": 90, "Ravi": 80}\nprint(scores)',"print(90)"),
("Data structures","comprehensions","List comprehensions","Build a list in one line.","Print the squares of 1 to 4.","print([n for n in range(1, 5)])","print([1, 4, 9, 16])"),
("Functions","functions","Write a function","def creates a function. return sends a value back.","Make square(4) print 16.","def square(n):\n    return n\n\nprint(square(4))","print(16)"),
("Functions","arguments","Arguments","*nums collects any number of values.","Make total() add all values.","def total(*nums):\n    return 0\n\nprint(total(1, 2, 3))","print(6)"),
("Functions","lambda","Lambda","A lambda is a small one-line function.","Make double give 10.","double = lambda x: x\nprint(double(5))","print(10)"),
("Object-oriented","classes","Classes and objects","__init__ sets up a new object.","Print the dog's name, Tommy.",'class Dog:\n    def __init__(self, name):\n        self.name = name\n\nd = Dog("Tommy")\nprint(d)','print("Tommy")'),
("Object-oriented","inheritance","Inheritance","A child class gets its parent's methods.","Make Dog inherit Animal.",'class Animal:\n    def eat(self):\n        print("Eating")\n\nclass Dog:\n    pass\n\nDog().eat()','print("Eating")'),
("Object-oriented","overriding","Method overriding","A child class can replace a parent method.","Make Dog print Bark.",'class Animal:\n    def sound(self):\n        print("...")\n\nclass Dog(Animal):\n    pass\n\nDog().sound()','print("Bark")'),
("Object-oriented","encapsulation","Encapsulation","A leading underscore marks data as internal. @property reads it safely.","Make balance print 100.","class Account:\n    def __init__(self):\n        self._balance = 100\n\n    @property\n    def balance(self):\n        return 0\n\nprint(Account().balance)","print(100)"),
("Going further","exceptions","Exceptions","try and except handle errors.","Catch the error and print Cannot divide.","print(1 / 0)",'print("Cannot divide")'),
("Going further","files","File handling","with open() reads and writes files safely.","Write Hi, then read and print it.",'with open("a.txt", "w") as f:\n    f.write("")\n\nwith open("a.txt") as f:\n    print(f.read())','print("Hi")'),
("Going further","modules","Modules","import brings in ready-made code.","Print the square root of 16.","import math\nprint(math.pi)","print(4.0)"),
("Going further","generators","Generators","yield gives values one at a time.","Yield 1, 2 and 3.","def nums():\n    yield 1\n\nfor n in nums():\n    print(n)","print(1, 2, 3, sep='\\n')"),
("Going further","decorators","Decorators","A decorator adds behaviour around a function.","Print Start before Hello.",'def log(f):\n    def wrap():\n        f()\n    return wrap\n\n@log\ndef hello():\n    print("Hello")\n\nhello()','print("Start")\nprint("Hello")'),
]


def output_of(code):
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        exec(code, {})
    return buffer.getvalue().strip()


KEYS = ("section", "slug", "title", "text", "task", "code", "solution")
LESSONS = [dict(zip(KEYS, row)) for row in DATA]
for n, item in enumerate(LESSONS):
    item["expected"] = output_of(item["solution"])
    item["order"] = n

from content import NOTES

for item in LESSONS:
    item["points"], item["example"] = NOTES.get(item["slug"], ([], ""))
