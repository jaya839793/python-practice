# Week 1 test

# 1. Seconds to hours, minutes and seconds
sec = int(input("Enter seconds: "))
hours = sec // ___
rest = sec % ___
minutes = rest // ___
seconds = rest % ___
print(hours, "hours", minutes, "minutes", seconds, "seconds")

# 2. Sum of the digits of a 3-digit number
num = int(input("Enter a 3 digit number: "))
first = num // ___
middle = (num // ___) % ___
last = num % ___
print(first + middle + last)

# 3. Palindrome
palin = input("Enter a word: ")
if palin == palin[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")

# 4. Number of words and capital letters
sen = input("Enter a sentence: ")
print(len(sen.split()))
print(sen.upper())

# 5. Sum of the even numbers
nums = [4, 9, 2, 7, 12]
total = 0
for n in nums:
    if n % 2 == 0:
        total += n
print(total)

# 6. Numbers from 1 to n divisible by 5, and how many
n = int(input("Enter a number: "))
count = 0
for i in range(1, n + 1):
    if i % 5 == 0:
        count += 1
        print(i)
print(count)

# 7. enumerate
names = ["Ravi", "Asha", "Kumar"]
for index, name in enumerate(names, start=1):
    print(index, name)

# 8. zip and total price
items = ["pen", "book", "bag"]
prices = [10, 50, 200]
total = 0
for item, price in zip(items, prices):
    total += price
    print(f"{item} costs {price}")
print(total)