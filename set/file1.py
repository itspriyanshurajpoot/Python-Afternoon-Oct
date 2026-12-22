# Set : It is a data type in python
# Unordered
# Mutable
# Do not allow dublicates
# Do  allow allow indexing


# Creating set
# Using {}
my_set1 = { 2, "True", True, (2, 3, 4), 10, "Hello"}
my_set2 = set([1, 2, "True", True, (2, 3, 4), 10, "Hello"])

print(my_set1, type(my_set1))
print(my_set2, type(my_set2))

# Adding element to a set
# using add(element) : It will add the element in a set, if the element is already present then there will be no affect on set
my_set1.add(20)
print(my_set1)

my_set1.add(20)
print(my_set1)

# update(elements) : It will add those elements which are not present in a set 
my_set1.update({20, 30, 40})
print(my_set1)

# Removing elements
# remove(element) : It will delete the element if found, if not it will raise and error
my_set1.remove(1)
print(my_set1)

# my_set1.remove(100) # It will raise KeyError 
# print(my_set1)

# discard(element) : It will delete the element if present, do nothing if it is not present
my_set1.discard(100)
print(my_set1)

# pop() : It will delete the arbitrary element and return back to you
value = my_set1.pop()
print(my_set1)
print(value, my_set1)

# clear() : It will clear the set

# Accessing element
if 100 in my_set1:
    print("Element is present")


# Set operations
A = {1, 2, 3, 4}
B = {4, 5, 6, 1}

# Union
print(A | B) # {1, 2, 3, 4, 5, 6}
A.union(B) # {1, 2, 3, 4, 5, 6}

# Intersection
print(A & B) # {1, 4}
A.intersection(B) # {1, 4}

# Difference
print(A - B) # {2, 3}
print(B - A) # {5, 6}
A.difference(B) # {2, 3}

# Symmetric difference
print(A ^ B) # {2, 3, 5, 6}
A.symmetric_difference(B) # {2, 3, 5, 6}

C = {1, 2, 3, 4}
D = {1, 2}

print(C.issuperset(D)) # True
print(D.issubset(C)) # True

# Frozen Set
frozzen_A = frozenset(A)


