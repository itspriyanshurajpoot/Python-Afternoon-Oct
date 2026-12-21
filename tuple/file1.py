# Tuple :
# It is in-built sequence data type in python
# Allow indexing
# Immutable
# Allow dublicates
# Can store multiple values 
# Ordered

# Creating :
# By using ()
tuple1 = (1, 2, "Hello", True)

# By using tuple() constructor
tuple2 = tuple([2, 3, 4, 4])
print(type(tuple1))
print(type(tuple2))


# Nested tuple
tuple3 = (1, 2, 3, (55, 9, 'A'))

# Indexing
print(tuple3[1]) # 2

# Slicing
print(tuple3[1:3:1]) # (2, 3)
print(tuple3[3][-1:0:-1]) # ('A', 9)

# Iterating through tuples
for index, element in enumerate(tuple3) :
    print(index, element, sep=":")

# enumerate() returns index and the respective elements

# Tuple immutibility
print(tuple1[1])
# tuple1[1] = 5

# Concatination
t1 = (1, 2, 3)
t2 = (4, 5, 6)
print(t1 + t2)

# Repitation
print(t1 * 3)

# Packing 
a = 1, 2, 3, 4, 1
print(a, type(a)) # (1, 2, 3, 4) <class 'tuple'>

# Unpacking
b, c, d, e, f = a
print(b, c, d, e) # 1 2 3 4

print(a.index(2)) # 1
print(a.count(1)) # 2

# Advantage of using tubles
# Immutable
# Memory efficient
# Fast as compare list
# Hashing