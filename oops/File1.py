# OOPs : Object Oriented Programming
# It is a programming paradigm in which we write code with the help of classes and objects

# There are four piller of OOPs
# 1. Encapsulation : It is a piller of oops in which we bind the private data with the corresponding function.
# 2. Inheritance : It is a piller of oops in which child class inherit the properties and behavious of parent class.
# 3. Polymorphishm : In polymorphishm, an object can change its behaviour based on which object they called.
# 4. Abstraction : In abstraction we hide unnecessary details and show only important detail.


class Student :
    

    def __init__(self, name, age, gender, marks):
        self.name = name
        self.age = age
        self.gender = gender
        self.marks = marks

    @classmethod
    def changeCollegeName(cls, name):
        cls.collageName = name 

    @classmethod
    def displayName(cls):
        print(cls.collageName)

    def __str__(self):
        return f"Name is {self.name}, Age is {self.age}, Gender is {self.gender} and Marks is {self.marks}"



std1 = Student("ABC", 20, "Female", 90)
print(std1)

std2 = Student("XYZ", 30, "Male", 80)
# std2.displayInstanceVariable()
print(std2)

Student.changeCollegeName("PQR")
Student.displayName()
