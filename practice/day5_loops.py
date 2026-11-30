# Day 5: Loops

# 1. Print numbers 1 to 10
for i in range(1, 11):
    print(i)

# 2. Multiplication table
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# 3. Sum of numbers from 1 to n
n = int(input("Enter a number: "))
total = 0
for i in range(1, n + 1):
    total += i
print(total)

# 4. Numbers from 1 to 30 divisible by 3, and how many
count = 0
for i in range(1, 31):
    if i % 3 == 0:
        print(i)
        count += 1
print(count)

# 5. Ask for the password until it is correct
password = input("Enter the password: ")
while password != "python":
    password = input("Enter the password: ")
print("Correct")