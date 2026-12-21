# Question : Check a number is even or odd
# num1 = int(input("Enter the number "))

# if (num1 % 2 == 0) :
#     print("Even number")
# else:
#     print("Odd number")


# Question 2: Check a character is vowel or consonent
# character = input("Enter the character : ")

# if (character == 'a' or character == 'i' or character == 'e' or character == 'o' or character == 'u' or character == 'A' or character == 'I' or character == 'E' or character == 'O' or character == 'U') :
#     print("Vowel")

# else :
#     print("Consonent")

character = input("Enter the character : ")

vowels = "aeiouAEIOU"
if character in vowels :
    print("Vowel")

else :
    print("Consonent")


