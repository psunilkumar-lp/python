# Chapter 19: File Handling

# Writing to a file
with open("students.txt", "w") as file:
    file.write("Name,Grade\n")
    file.write("Alice,A\n")

# Reading from a file
with open("students.txt", "r") as file:
    content = file.read()
    print("File content:\n", content)

# Appending to a file
with open("students.txt", "a") as file:
    file.write("Bob,B\n")