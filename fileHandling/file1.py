# Creating file

# file = open('./../conditional/demo.txt', mode='x') # relative position
# open('C:\\Seed\\Light-house\\Python-Afternoon-OCT\\dictionary\\demo.txt', mode='x') # absolute position
# print("File created successfully")

# Write mode
# file = open('demo.txt', mode='w') # If the file exists, then it will delete the existing content and write the new content otherwise it will create the file and write the content inside it.
# file.write("This is my second line")

# Append mode
# file = open('demo.txt', mode='a')
# file.write('\nThis is my third line')

# Read mode
# file = open('demo.txt')
# content = file.read()
# print(content.upper())

import os


# Deleting the file
# os.remove('demo.txt')
# print("Deleted...")

# Create directory
# try:
#     file = open('demo.txt', 'w')
#     os.mkdir('./../new_dir')
#     print("Directory created successfully")

# except FileExistsError as e:
#     file.write(str(e))

# finally :
#     file.close()

# Rename directory
# os.rename('./../new_dir', './../udt_dir')

# os.rmdir('./../udt_dir')
# print("Directory deleted successfully...")

import shutil
shutil.rmtree('./../udt_dir')
print("Directory deleted successfully...")