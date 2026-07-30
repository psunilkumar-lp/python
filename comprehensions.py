# Chapter 20: Comprehensions

# List comprehension
squares = [x ** 2 for x in range(5)]
print("Squares:", squares)

# Dictionary comprehension
students = ["Alice", "Bob"]
marks = [85, 92]
marks_dict = {student: mark for student, mark in zip(students, marks)}
print("Marks dictionary:", marks_dict)

# Set comprehension
numbers = [1, 2, 2, 3, 4]
unique_numbers = {x for x in numbers}
print("Unique numbers:", unique_numbers)