# Chapter 18: Modules and Packages

# Importing modules
import math
print("Square root of 25:", math.sqrt(25))

# Using alias
import math as m
print("2 raised to 3:", m.pow(2, 3))

# From import
from math import sqrt, factorial
print("Square root of 36:", sqrt(36))
print("Factorial of 5:", factorial(5))

# Custom module (example only)
# Save this as mymodule.py in the same folder:
# def sum(a, b):
#     return a + b
# def mul(a, b):
#     return a * b