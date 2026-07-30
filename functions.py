# Chapter 17: Functions

# Defining a function
def add(a, b):
    return a + b

result = add(10, 20)
print("Addition result:", result)

# Lambda function
tempconvert = lambda c: 1.8 * c + 32
print("Temperature in Fahrenheit:", tempconvert(34))

# Recursion
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

print("Factorial of 5:", factorial(5))