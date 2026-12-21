l1 = [10, 20, 30, 40]
name = "Vaishnavi"

sum = 0
for element in l1 :
    sum += element

print(sum)

count = 0
for character in name:
    vowel = "aeiouAEIOU"
    if(character in vowel):
        count += 1

print("Number of vowels are ", count)


for i in range(10, 0, -1):
    if (i == 7):
        break
    print(i, end=" ")
else:
    print("For loop executed successfully...")

# break is a keyword which break the loop in between.
# continue is a keyword which skip the iteration
# else block executes if the for loop complete successfully.

# While loop

# count = 1
# while (count <= 10):
#     print(count)
#     count += 1

count = 1
while (count <= 10):
    pass # It is used to skip the body

