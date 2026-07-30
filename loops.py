# Chapter 13: Looping Statements

# for loop
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# for loop with range
for i in range(5):
    print(f"Number: {i}")

# nested for loop (pattern printing)
n = int(input("Enter number of rows: "))
for i in range(1, n):
    for j in range(1, i):
        print(j, end="")
    print()

# while loop
count = 1
while count <= 5:
    print(f"Count: {count}")
    count += 1

# while loop with user input
password = ""
while password != "secret123":
    password = input("Enter the password: ")
print("Access granted!")

# while-else loop
count = 1
while count <= 3:
    print(f"Count: {count}")
    count += 1
else:
    print("Loop completed normally!")