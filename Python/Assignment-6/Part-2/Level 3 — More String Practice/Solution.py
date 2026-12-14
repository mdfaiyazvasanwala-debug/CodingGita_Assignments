
# Level 3 - More String Practice

# Question-86: Count Words
# s = input("Enter a sentence: ")
# words = s.split()
# print("Total words:", len(words))


# # Question-87: Replace All 'a' with 'e'
# s = input("Enter a string: ")
# print("Result:", s.replace("a", "e"))


# # Question-88: Check for a Character
# s = input("Enter a string: ")
# ch = input("Enter a character: ")

# if ch in s:
#     print(True)
# else:
#     print(False)


# # Question-89: Compare Two Strings
# first = input("Enter first string: ")
# second = input("Enter second string: ")

# if first == second:
#     print(True)
# else:
#     print(False)


# # Question-90: Count Digits in a String
# s = input("Enter a string: ")
# count = 0

# for ch in s:
#     if "0" <= ch <= "9":
#         count += 1

# print("Total digits:", count)


# # Question-91: Count Uppercase Letters
# s = input("Enter a string: ")
# count = 0

# for ch in s:
#     if "A" <= ch <= "Z":
#         count += 1

# print("Uppercase letters:", count)


# # Question-92: Count Lowercase Letters
# s = input("Enter a string: ")
# count = 0

# for ch in s:
#     if "a" <= ch <= "z":
#         count += 1

# print("Lowercase letters:", count)


# # Question-93: Remove All Vowels
# s = input("Enter a string: ")
# result = ""

# for ch in s:
#     if ch.lower() not in "aeiou":
#         result += ch

# print("Without vowels:", result)


# # Question-94: Remove All Digits
# s = input("Enter a string: ")
# result = ""

# for ch in s:
#     if not ("0" <= ch <= "9"):
#         result += ch

# print("Without digits:", result)


# # Question-95: Toggle Character Case
# s = input("Enter a string: ")
# result = ""

# for ch in s:
#     if "a" <= ch <= "z":
#         result += ch.upper()
#     elif "A" <= ch <= "Z":
#         result += ch.lower()
#     else:
#         result += ch

# print("Toggled string:", result)
