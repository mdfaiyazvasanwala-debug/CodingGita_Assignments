
# Level 2 - Basic String Logic

# Question-76: Length of a String
s = input("Enter a string: ")
print("Length:", len(s))


# Question-77: Print Each Character
s = input("Enter a string: ")
for ch in s:
    print(ch)


# Question-78: Count Vowels
s = input("Enter a string: ")
count = 0

for ch in s:
    if ch.lower() in "aeiou":
        count += 1

print("Vowels:", count)


# Question-79: Count Consonants
s = input("Enter a string: ")
count = 0

for ch in s:
    if "a" <= ch.lower() <= "z" and ch.lower() not in "aeiou":
        count += 1

print("Consonants:", count)


# Question-80: Convert to Uppercase
s = input("Enter a string: ")
print("Uppercase:", s.upper())


# Question-81: Convert to Lowercase
s = input("Enter a string: ")
print("Lowercase:", s.lower())


# Question-82: Reverse a String
s = input("Enter a string: ")
print("Reverse:", s[::-1])


# Question-83: Palindrome String
s = input("Enter a string: ")

if s == s[::-1]:
    print(True)
else:
    print(False)


# Question-84: Count a Specific Character
s = input("Enter a string: ")
count = 0

for ch in s:
    if ch == "a" or ch == "A":
        count += 1

print("Count:", count)


# Question-85: Remove All Spaces
s = input("Enter a string: ")
print("Without spaces:", s.replace(" ", ""))
