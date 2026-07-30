# Chapter 9: Operators

# Arithmetic Operators
a = 10
b = 3
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)

# Assignment Operators
x = 20
x += 10
x -= 5
x *= 2
x /= 5
x %= 3
x //= 2
x **= 2
print("Final value of x:", x)

# Relational Operators
x = 5
y = 10
print(x == y)
print(x != y)
print(x < y)
print(x > y)
print(x <= y)
print(x >= y)

# Logical Operators
has_license = True
has_car = False
age = 22

can_drive = age > 18 and has_license
print("Can drive:", can_drive)

has_friend_with_car = True
can_get_ride = has_car or has_friend_with_car
print("Can get ride:", can_get_ride)

is_student = not(age >= 26)
print("Is student:", is_student)

# Bitwise Operators
x = 10
y = 4
print("Bitwise AND:", x & y)
print("Bitwise OR:", x | y)
print("Bitwise XOR:", x ^ y)
print("Bitwise NOT:", ~x)
print("Left Shift:", x << 1)
print("Right Shift:", x >> 1)