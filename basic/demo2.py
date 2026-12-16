
 
name = "ABC"
age = 30
# My name is ABC and age is 30


# Using comma
print("My name is", name, "and age is", age,sep=" ", end="\n")

print("========================")

# Concatination
print("My name is " + name + " and age is " + str(age))

print("========================")

# % formatting
print("My name is %s and age is %d"%(name, age))

print("========================")

# str.format()
print("My name is {} and age is {}".format(name, age))

# f-string
print(f"My name is {name} and age is {age}")


# Operators

# Arithmatic operators : +, -, *, /, //, **, %

a = 10
b = 3

print(a + b) # 13
print(a - b) # 7
print(a * b) # 30
print(a / b) # 3.33
print(a // b) # Q- 3
print(a % b) # 1
print(a ** b) # 1000


# Assignment operator : =, +=, -=, *=, /=, //=, %=, **=

# Conditional/Comparison operator : ==, >, >=, <, <=, !=

# Membership operator (in, not in)
l1 = [1, 2, 4]

print(3 in l1)
print(3 not in l1)

# Identity operaotor (is, is not)
# Mutable : We can change the value of object after creation
l1 = [1, 2, 3]
l2 = [1, 2, 3]

print(l1 is l2) # False
print(l1 is not l2) # True

# Immutable : We cannot change the value of object after creation, if we try to do so a new object gets created and the refrence refer the new object
name = "Hello"
name2 = "Hello"

print(name is name2) # True
print(name is not name2) # False

# Bitwise operator
print(11 & 15)
print(11 | 15)
print(11 ^ 15)
print(15 >> 2)
print(15 << 2)