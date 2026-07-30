# Chapter 14: Miscellaneous Control Statements

# break
numbers = [1, 2, 3, 4, 5, 6]
for num in numbers:
    if num == 4:
        print("Found 4! Breaking loop.")
        break
    print(num)

# continue
for num in range(1, 11):
    if num % 2 == 0:
        continue
    print(num)

# pass
def calculate_tax(income):
    pass  # Placeholder for future implementation

# return
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(f"Sum: {result}")

# assert
def divide(a, b):
    assert b != 0, "Cannot divide by zero!"
    return a / b

print(divide(10, 2))