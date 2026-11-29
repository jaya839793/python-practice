# Day 3: Strings

# 1. Name: length, first letter, last letter, capital letters
name = input("Enter a name: ")
print(len(name))
print(name[:1])
print(name[-1])
print(name.upper())

# 2. Word: first 3 letters and last 3 letters
word = input("Enter a word: ")
print(word[:3])
print(word[-3:])

# 3. Sentence: replace spaces with -, count words
sentence = input("Enter a sentence: ")
print(sentence.replace(" ", "-"))
print(len(sentence.split()))

# 4. f-string
name = input("Enter your name: ")
city = input("Enter your city: ")
print(f"My name is {name} and I live in {city}.")

# 5. Palindrome
word = input("Enter a word to check if it is a palindrome: ")
reversed_word = word[::-1]
print(reversed_word)
if word == reversed_word:
    print("Palindrome")
else:
    print("Not palindrome")