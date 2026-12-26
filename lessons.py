# Add a lesson by adding one more dictionary to this list.
LESSONS = [
    {
        "slug": "print",
        "title": "Print your first message",
        "text": "print() shows text on the screen. Put text inside quotes.",
        "task": "Print exactly: Hello, Python",
        "code": 'print("Hi")',
        "expected": "Hello, Python",
    },
    {
        "slug": "loops",
        "title": "Python loops for beginners",
        "text": "A for loop repeats code. range(1, 4) gives 1, 2, 3.",
        "task": "Print the numbers 1 to 5, one per line.",
        "code": "for i in range(1, 4):\n    print(i)",
        "expected": "1\n2\n3\n4\n5",
    },
    {
        "slug": "functions",
        "title": "Write a function",
        "text": "def creates a function. return sends a value back.",
        "task": "Make square(n) return n times n, so this prints 16.",
        "code": "def square(n):\n    return n\n\nprint(square(4))",
        "expected": "16",
    },
    {
        "slug": "overriding",
        "title": "Method overriding",
        "text": "A child class can replace a method from its parent.",
        "task": "Override sound() in Dog so it prints Bark.",
        "code": 'class Animal:\n    def sound(self):\n        print("...")\n\nclass Dog(Animal):\n    pass\n\nDog().sound()',
        "expected": "Bark",
    },
]
