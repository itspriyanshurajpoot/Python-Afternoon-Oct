try :
    num1 = int(input("Enter the first number : "))
    num2 = int(input("Enter the Second number : "))

    print(num1 / num2)

    l1 = [1, 2, 3, 4, 5]
    print(l1[4])
   
except ValueError as e:
    print(f"{e}")
    # important code

except IndexError as e:
    print(f"{e}")

except ZeroDivisionError as e:
    print(f"{e}")

except Exception as e:
    print(f"{e}")

else:
    print("Exception did not occur")

finally :
    print("Code executed...")
