class ElementAlreadyExist(Exception):
    def __init__(self, message):
        super().__init__(message)


def addElement(my_list, element):
    if element in my_list:
        raise ElementAlreadyExist("Element already exists in list")

    my_list.append(element)


my_list = [1, 2, 3, 4, 5]


try:
    addElement(my_list, 5)

except ElementAlreadyExist as e:
    print(f"{e}")