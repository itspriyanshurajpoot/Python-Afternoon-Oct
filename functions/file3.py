def outer_function():
    print("I am outer function")

    def inner_function():
        print("I am inner function")

    return inner_function

inner = outer_function()
inner()


# Closure : Closure is a nested function in which the outer function return the inner function and if inner function uses the local variavke of outer function then it remembers its value.
def power(b):
    def exp(e):
        return b ** e

    return exp

inner1 = power(2)
value1 = inner1(3)
print(value1)

inner2 = power(3)
value2 = inner2(3)
print(value2)

# Lambda
def sum(a, b):
    return a + b

sum(2, 3) # 5

sum1 = lambda a, b: a + b
value = sum1(4, 5)
print(value)