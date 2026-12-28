class ParentA :
    def displayMessage(self): # Inherited function
        print("I am parent class...")


class ParentB :
    def seyHello(self): # Overridden function
        print("I am parent B class...")


class ChildA(ParentA, ParentB): # Multiple Inheritance
    def greet(self): # Specialized function
        print("Good morning...")

    def sayHello(self): # Overriding function
        print("I am child a class...")


childA = ChildA()
childA.greet()
childA.displayMessage()
childA.seyHello()


class ChildB(ChildA): # Multilevel Inheritance
    pass

cB = ChildB()

class ChildC(ParentA): # Hierarichal inheritance
    pass

