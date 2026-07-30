# Chapter 10: Lists

# List creation and access
L = [20, 30, 40, 60, 70, 122]
L[3] = 999
L[-1] = 666
print("Modified list:", L)

# List slicing
I = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]
print("Slice [2:7]:", I[2:7])
print("Slice [2:10:3]:", I[2:10:3])
print("Reverse slice [-3:-8:-3]:", I[-3:-8:-3])

# Built-in functions
I = [20, 90, 30, 50, 40, 60, 80, 70]
print("Length:", len(I))
print("Max:", max(I))
print("Min:", min(I))
print("Sum:", sum(I))
print("Sorted:", sorted(I))
print("Sorted Desc:", sorted(I, reverse=True))
print("Reversed:", list(reversed(I)))

# List methods
L = [2, 3, 6, 8, 2, 9, 2, 3]
L.append(7)
L.remove(9)
L.pop()
L.pop(3)
L.insert(3, 9)
print("Count of 2:", L.count(2))
print("Index of 2:", L.index(2))
L.sort()
L.reverse()
LL = [33, 44, 66]
L.extend(LL)
print("Final list:", L)