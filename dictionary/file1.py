# Dictionary
# Store elements in a key-value pair
# Key must be unique
# Value can be dublicate
# Ordered
# Mutable

# Creating dictionary
my_dict1 = {} # Empty dictionary not set
print(type(my_dict1))

my_dict2 = {
    "name" : "ABC",
    "age" : 20,
    "class" : 10,
    "subject" : ["SQL", "Python"],
    "address" : {
        "city" : "Pune",
        "state" : "Maharashtra"
    }
}

print("Type of Dict 2", type(my_dict2))

# using dict()
my_dict3 = dict(name="ABC", age=20)
print("Type of Dict 3", type(my_dict3))

# Accessing elements
print(my_dict2["address"]) # {'city': 'Pune', 'state': 'Maharashtra'}
print(my_dict2["address"]["city"]) # Pune

# Iterating on dictionary
# 1st method
for key in my_dict2:
    print(key, my_dict2[key], sep=":")

print("--------------------------------------")

# Method 2 : values() return list of values
for element in my_dict2.values():
    print(element, end=" ")

# Method 3 : keys() : returns the list of key

# Method 4: 
for key, value in my_dict2.items():
    print(key,value, sep=":")


# Updating the element
my_dict2["name"] = "MNO" # If the key is already present, then it will update the value of the key
print(my_dict2)

my_dict2["gender"] = "Female" # If the key is not present, then it will add new key value pair.
print(my_dict2)

# Removing elements
# pop(key) : It will delete the key value and return the value
value = my_dict2.pop("class")
print(value, my_dict2)

# popitems() : Remove and return the last inserted key value pair
key, value = my_dict2.popitem()
print(f"{key}:{value}", my_dict2)

# del
del my_dict2["name"]
print(my_dict2)

# clear() : clear the whole dictionary
my_dict2.clear()
print(my_dict2)