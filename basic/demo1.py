# Keywords : Keywords are some reserved words for the python whose meaning are pre-defined.

import keyword
print(keyword.kwlist) # It helps to display the list of keyword

print(keyword.iskeyword('breakk')) # It helps to check whether a word is keyword or not


# Identifiers : These are the names which help us to identify the objects (variables, classes, functions etc)

# Rules to define identifiers
# 1. We cannot use space in our identifiers
# 2. We can use (A-Z, a-z, 0-9, _) to declare any identifiers
# 3. We cannot use any special characters (except _)
# 4. We can use digits only at the mid or last of the identifiers

# Variables : Variables are the words who refers a memory locations.
a1 = 10
a = 20

# Literals : The value we assigned to our variables are called literals. It can be Integer literal, String literals etc
name = "Rishi" # String literals
age = 23 # Integer literals
salary = 40000.0 # Floating literals


# Comments : The line which we don't want to execute by the python is called comments.
# The are two types of comments :
# Single line comments : #
# Multi line comments : '''   ''', """   """


# Constants : Constants are something whose value can be change after initialization.
# There is nothing in python to define constants, so if you want to declare constant you can just write the name in Uppercase
PI = 3.14 

# Data types : There are total 9 data types in python
age = 10 
cmpNum = 3 + 5j 
salary = 30000.0 # 
isPrime = True #
name = "Vaishnavi" # 
marks_list = [80, 90, 98, 78, 90] # 
names_tuple = ("Rishi", "Mani", "Saurabh") # 
salary_set = {30000, 90000, 100000} # 
student_details = {
    "name" : "Rishi",
    "age" : 20,
    "class" : 12,
    "courses" : ["SQL", "Python", "Excel"]
} #


print(age, type(age)) # 10 <class 'int'>
print(cmpNum, type(cmpNum)) # (3+5j) <class 'complex'>
print(salary, type(salary)) # 30000.0 <class 'float'>
print(isPrime, type(isPrime)) # True <class 'bool'>
print(name, type(name)) # Vaishnavi <class 'str'>
print(marks_list, type(marks_list)) # [80, 90, 98, 78, 90] <class 'list'>
print(names_tuple, type(names_tuple)) # ('Rishi', 'Mani', 'Saurabh') <class 'tuple'>
print(salary_set, type(salary_set)) # {30000, 90000, 100000} <class 'set'>
print(student_details, type(student_details)) # {'name': 'Rishi', 'age': 20, 'class': 12, 'courses': ['SQL', 'Python', 'Excel']} <class 'dict'>

# Type casting : When we try to convert the data type of a value from one to another, is called type casting/convertion
# There are two types of conversion
# 1. Implicit : Python automatically converts the data type.
x= 10
y = 20.5

z = x + y
print(z, type(z))

# 2. Explicit : We need to convert the data type.
name = "Priyanshu"
age = 23

msg = "My name is " + name + " and age is " + str(age)
print(msg)

# Functions for explicit type casting
# 1. int(x) : convert x into integer
# 2. float(x) : convert x into float
# 3. str(x) : convert x into string
# 4. bool(x) : convert x into boolean
# 5. complex(x) : convert x into complex
# 6. dict(x) : convert x into dictionary
# 7. set(x) : convert x into set
# 8. list(x) : convert x into list
# 9. tuple(x) : convert x into tuple 


# Question : Take two number from the user and display their sum
print("Enter the first number : ")
num1 = float(input())
num3 = int(num1)
print("Enter the second number : ")
num2 = int(input())

print("Sum is ", num3 + num2)

