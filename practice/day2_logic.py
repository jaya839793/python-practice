
# 1. Seconds to minutes and seconds
seconds = int(input("Enter seconds: "))
minutes = seconds // 60
remaining_seconds = seconds % 60
print(minutes, "minutes", remaining_seconds, "seconds")


# 2. Days to weeks and days
days = int(input("Enter days: "))
weeks = days // 7
remaining_days = days % 7
print(weeks, "weeks", remaining_days, "days")


# 3. Rupees to ₹100 notes and rupees left
rupees = int(input("Enter rupees: "))
notes = rupees // 100
remaining = rupees % 100
print(notes, "notes, ₹", remaining, "left")


# 4. Print first, middle and last digit of a 3-digit number
num = int(input("Enter a 3-digit number: "))
first = num // 100
middle = (num // 10) % 10
last = num % 10
print(first, middle, last)


# 5. Sum of digits of a 3-digit number
num = int(input("Enter a 3-digit number: "))
first = num // 100
middle = (num // 10) % 10
last = num % 10
total = first + middle + last
print(total)
