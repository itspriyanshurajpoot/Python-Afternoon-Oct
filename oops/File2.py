class Boy:
    def __init__(self, name, age, gf):
        self.name = name
        self.age = age
        self.gender = 'Male'
        self.__gf = gf

    def setGf(self, gfName):
        self.__gf = gfName


    def displayGf(self, name):
        if (name == "ABC"):
            return self.__gf


b1 = Boy("ABC", 20, "XYZ")
print(b1.name)
print(b1.displayGf("ABC"))
b1.setGf("PQR")
print(b1.displayGf("ABC"))
