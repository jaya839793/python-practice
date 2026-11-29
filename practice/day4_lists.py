# Day 4: Lists

nums = [10, 25, 3, 40, 15]

# 1. First item, last item, length, sum, biggest and smallest
print(nums[0])
print(nums[-1])
print(len(nums))
print(sum(nums))
print(max(nums), min(nums))

# 2. Add 50 at the end, add 5 at the start, remove 3
nums.append(50)
print(nums)
nums.insert(0, 5)
print(nums)
nums.remove(3)
print(nums)

# 3. Sorted lists
print(sorted(nums))
print(sorted(nums, reverse=True))

# 4. Found or not found
num = int(input("Enter a number to find if it is in the list: "))
if num in nums:
    print("Found")
else:
    print("Not found")

# 5. Multiply by 2, then even numbers only
for n in nums:
    print(n * 2)

for n in nums:
    if n % 2 == 0:
        print(n)