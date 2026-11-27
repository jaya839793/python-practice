# Day 1: Operators

# A: Predictions
print(20 // 6)    # 3
print(20 % 6)     # 2
print(2 ** 5)     # 32
print(9 // 2)     # 4
print(9 % 2)      # 1
print(10 / 4)     # 2.5
print(7 % 7)      # 0
print(3 % 5)      # 3
print(100 // 7)   # 14
print(100 % 7)    # 2

# B1: Minutes to hours
minutes = int(input("Enter minutes: "))
hours = minutes // 60
left = minutes % 60
print(hours, "hours", left, "minutes")

# B2: Even or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# B3: Last digit
num = int(input("Enter a 3 digit number: "))
last = num % 10
rest = num // 10
print(last)
print(rest)