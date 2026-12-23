# Functions
# It is a block of code which perform some specific task
# Advantages
# 1. Modularity
# 2. Reusibility
# 3. Less complex
# 4. Easy to maintain

# Types of functions
# Built-in function
# These are the functions which are given or implemented by the python.
# Example: print(), input(), int(), float(), type(), len() etc
# Everyone can use built in functions

# User-defined function
# These are the functions which are introduced by the user for their own requirement.
# One the owner of the function can use that.


# There are two parts of function
# 1. Function declaration
def greet():
    """This will print good morning""" # docstring
    print("Good morning!")

def selfCount(element):
    """This will count the number of elements"""
    count = 0
    for value in element:
        count += 1

    return count

# 1. Call the function
greet()
value = selfCount("ABCD")
print("Count is", value)


# Based on argunments, There are 5 types of functions
# Positional argunments
def sum(a, b):
    print(a + b)

sum(2, 3)

# Keyword argunment
def difference(a, b):
    print(a - b)

difference(b=1, a=3)

# Defualt argunment
def multiply(a, b=1):
    print(a * b)

multiply(10)


# Arbitrary variable length argunment
def sumOfElements(*a):
    sum = 0
    for element in a:
        sum += element

    print(sum)

sumOfElements(1, 2, 3, 4, 15)

# Arbitrary key worded argunments
def details(**a) :
    for key in a:
        print(key, a[key], sep=":")

details(name="ABC", age=20)


# Nested Function
def outer_function():
    print("I am outer function")

    def inner_function():
        print("I am inner function")

    inner_function()

outer_function()

