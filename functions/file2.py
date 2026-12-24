# Scope in python
# There are three scope in python
# 1. Global
# 2. Enclosing
# 3. Local


name = "Anjali"

def outer_function():
    global name
    name = "Gayetri"

    def inner_function():
        name = 'Shreya'
        print(name) # Shreya

    print(name) # Geyetri
    inner_function()

outer_function()

print(name) # Anjali




