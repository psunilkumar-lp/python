# Chapter 16: Dictionaries

# Creating dictionaries
d = {1: "Sunday", 2: "Monday", 3: "Tuesday"}
d1 = {"A": "Apple", 12: "Months", "city": "Hyderabad"}

# Accessing and updating
d[1] = "Month First Day"
d["Wl"] = "Welcome to India"
d["A"] = "Amazing Apple"

# Built-in methods
print(d.get("name", "Not Found"))
d.update({"age": 26, "country": "USA"})
d.setdefault("state", "California")

# Iterating
my_dict = {'a': 1, 'b': 2, 'c': 3}
for key in my_dict:
    print("Key:", key)

for value in my_dict.values():
    print("Value:", value)

for key, value in my_dict.items():
    print(f"{key}: {value}")