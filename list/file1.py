# List : In-built Sequence data type
# Allow indexing
# Mutable (We can change the value of the object after creation)
# Dynamic Size Array (Memory can automatically grow or shrinks)
# Allow dublicates
# Store multiple values (Homogeneous or Heterogeneous)
# Orderd (You get the value in order you inserted)

# Creating list
# 1. By using []
list1 = [23, 43, 54, 33]

# 2. By using list() constuctor
list2 = list((23, 43, 21, 1))

print(type(list1))
print(type(list1))

# Nested list
list3 = [23, 45, [32, 43, 55, ["Hello", 43]]]


# Accessing elements
# Indexing
l1 = [1, 2, 3, 4, 5]
print(l1[1])
print(l1[-4])

#Slicing
l1 = [32, 43, "Hello", True, ["Rishi", "Mani", "Arpit", [23, 24, 23]]]
print(l1[4][3][1])
print(l1[4][0:2:1])
print(l1[4][3][-1:0:-1])


for element in l1[4][0:2:1] :
    print(element.upper()) 


# In-built function for adding element in a list
# 1. append(element) : It will add the element at the end of the list
l1 = [1, 2, 3]
l1.append(1)
print(l1) # [1, 2, 3, 1]

# 2. insert(index, element) : It will add the element at the given position
l1.insert(1, 10) 
print(l1) # [1, 10, 2, 3, 1]

# extend(elements) : It will add multiple element at a time
l1.extend("ABC")
print(l1)

# Updating list with the help of index
l1 = [1, 10, 2, 3, 1, 'A', 'B', 'C']
l1[4] = 20
print(l1) 

# Updating list with the help of slicing
l1[1:4:1] = "ABC", "XYZ", "MNO"
print(l1)

# Deleting element from list
# 1. remove(element) : It will delete the first occurance of specified element
l1 = [1, 2, 3,4 ,5 , 1]
l1.remove(1)
print(l1)

# 2. pop([index])
value = l1.pop(2)
print(value)
print(l1) # [2, 3, 5, 1]
value = l1.pop()
print(value)
print(l1) # [2, 3, 5]

# 3. clear() : It will clear the all element of the list
l1.clear()
print(l1)

# 4. del : it will delete the object and reference 
# del l1
# print(l1)


