# Strings : 
# It is in-built class in python which handle character data
# It is a sequence data type in python

# Way to define string
# Using ('')
name = 'XYZ'
print(type(name))

# Using ("")
name1 = "XYZ"
print(type(name1))

# 
name2 = """
This is a multi line comment
"""
print(type(name2))

name3 = '''
This is also a string
'''
print(type(name3))


# Indexing : When we store multiple characters as string, then each character has a particular position called index and this is called indexing.
name = "SEED Infotech"

print(name[3]) # D
print(name[8]) # o
print(name[-5]) # o

# Slicing : Slicing is a process to display the sub-part of the collection.
print(name[8:4:-1]) # ofnI
print(name[-5:-9:-1]) # ofnI
print(name[::]) # SEED Infotech
print(name[::-1]) # SEED Infotech
print(name[0::-1]) # SEED Infotech


# Comparing two strings
name1 = "ABC"
name2 = "ABC"
name3 = "abc"

print(name1 is name2) # True
print(name1 == name2) # True

print(name1 is name3) # True
print(name1 == name3) # True


# String repetation
content = "abc"
print(content * 3)

# Membership operator
print('a' in content) # True
print('A' in content) # False


# Escape sequence
print("Hello \n World")
print("Hello\tWorld")
print("Hello \"Python\"")
print('Hello \'Python\'')

# String formatting
name = "Rishi"
age = 23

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

# Built-in String functions in python
print(name.count('i')) 
print(name.upper())
print(name.lower())
print(name.capitalize())

sentence = "     Pune is a beautiful city  "
print(sentence.title())
print(sentence.strip())
print(sentence.index('i'))
