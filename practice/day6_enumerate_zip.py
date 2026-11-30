# Day 6: enumerate and zip

colors = ["red", "green", "blue", "yellow"]
names = ["Ravi", "Asha", "Kumar"]
marks = [80, 92, 75]

# 1. Each color with its number, starting from 1
for number, color in enumerate(colors, start=1):
    print(number, color)

# 2. Position and color, only for colors with more than 4 letters
for index, color in enumerate(colors):
    if len(color) > 4:
        print(index, color)

# 3. Name and mark
for name, mark in zip(names, marks):
    print(f"{name} scored {mark}")

# 4. Student with the highest mark
best_mark = None
best_name = ""
for name, mark in zip(names, marks):
    if best_mark is None or mark > best_mark:
        best_mark = mark
        best_name = name
print(f"{best_name} has the highest mark: {best_mark}")

# 5. Sum of each pair
a = [1, 2, 3]
b = [10, 20, 30]
for i, j in zip(a, b):
    print(i + j, end=" ")
print()