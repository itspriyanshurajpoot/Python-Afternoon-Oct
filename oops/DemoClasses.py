class Boy :
    def __init__(self, name, age, aN):
        self.name = name 
        self.age = age
        self.__adharNo = aN

    def setAdharNo(self, aN):
        self.__adharNo = aN


    def getAdharNo(self):
        return self.__adharNo

    def __str__(self):
        return f"Name is {self.name}, Age is {self.age}"

class Student(Boy):
    def __init__(self, name, age, aN, studentId):
        super().__init__(name, age, aN)
        self.studentId = studentId

    def __str__(self):
        return f"Name is {self.name}, Age is {self.age}, Stduent id is {self.studentId}"


b1 = Boy("PQR", 21, 1371289)
print(b1)

s1 = Student("ABC", 20, 12345, 101)
print(s1)

