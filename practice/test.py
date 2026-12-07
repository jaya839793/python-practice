
# 1. Convert days into years, months and days

days = int(input("Enter total days: "))

years = days // 365
days = days % 365

months = days // 30
days = days % 30

print(years, "years", months, "months", days, "days")


# 2. Product of digits of a 3-digit number

num = int(input("Enter a 3-digit number: "))

a = num // 100
b = (num // 10) % 10
c = num % 10

product = a * b * c

print(product)


# 3. Check palindrome (without using int)

num = input("Enter a number: ")

if num == num[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")


# 4. Count words and print the first word

sentence = input("Enter a sentence: ")

words = sentence.split()

print(len(words))
print(words[0])


# 5. Sum of numbers greater than 6

nums = [5, 12, 7, 20, 3]

total = 0

for num in nums:
    if num > 6:
        total += num

print(total)


# 6. Print numbers divisible by 4 and count them

n = int(input("Enter n: "))

count = 0

for i in range(1, n + 1):
    if i % 4 == 0:
        print(i, end=" ")
        count += 1

print()
print(count)


# 7. Use enumerate to print fruits with more than 4 letters

fruits = ["apple", "mango", "kiwi"]

for i, fruit in enumerate(fruits, start=1):
    if len(fruit) > 4:
        print(i, fruit)


# 8. Use zip to check student pass or fail

students = ["Ravi", "Asha", "Kumar"]
marks = [80, 92, 75]

count = 0

for name, mark in zip(students, marks):
    if mark >= 80:
        print(name, "Pass")
        count += 1
    else:
        print(name, "Fail")

print(count)
