# Question-101: Pairs of Digits with a Target Sum
# number = input("Enter a number: ")
# target = int(input("Enter target sum: "))

# for i in range(len(number)):
#     for j in range(i + 1, len(number)):
#         if int(number[i]) + int(number[j]) == target:
#             print(number[i], number[j])


# # Question-102: Digit Pairs with a Fixed Difference
# number = input("Enter a number: ")
# D = int(input("Enter difference: "))

# for i in range(len(number)):
#     for j in range(i + 1, len(number)):
#         if abs(int(number[i]) - int(number[j])) == D:
#             print(number[i], number[j])


# # Question-103: Repeated Digits in a Number
# number = input("Enter a number: ")

# for i in range(len(number)):
#     count = 0

#     for j in range(len(number)):
#         if number[i] == number[j]:
#             count += 1

#     if count > 1 and number.find(number[i]) == i:
#         print(number[i])


# # Question-104: Count Equal Digit Pairs
# number = input("Enter a number: ")
# count = 0

# for i in range(len(number)):
#     for j in range(i + 1, len(number)):
#         if number[i] == number[j]:
#             count += 1

# print(count)


# # Question-105: Common Characters in Two Strings
# first = input("Enter first string: ")
# second = input("Enter second string: ")

# for i in range(len(first)):
#     found = False

#     for j in range(len(second)):
#         if first[i] == second[j]:
#             found = True

#     if found and first.find(first[i]) == i:
#         print(first[i])


# # Question-106: Check Whether Two Strings Share a Character
# first = input("Enter first string: ")
# second = input("Enter second string: ")
# found = False

# for i in range(len(first)):
#     for j in range(len(second)):
#         if first[i] == second[j]:
#             found = True

# print(found)


# # Question-107: Seating Plan
# rows = int(input("Enter number of rows: "))
# seats_per_row = int(input("Enter seats per row: "))

# for i in range(1, rows + 1):
#     print("Row", i, end=": ")

#     for j in range(1, seats_per_row + 1):
#         print(j, end=" ")

#     print()


# # Question-108: Student Marks and Class Total
# students = int(input("Enter number of students: "))
# tests = int(input("Enter number of tests: "))
# class_total = 0

# for i in range(1, students + 1):
#     student_total = 0

#     for j in range(1, tests + 1):
#         marks = int(input("Enter marks: "))
#         student_total += marks

#     print("Student", i, "total:", student_total)
#     class_total += student_total

# print("Class total:", class_total)


# # Question-109: Daily Rainfall Summary
# days = int(input("Enter number of days: "))
# stations = int(input("Enter number of stations: "))

# for i in range(1, days + 1):
#     day_total = 0

#     for j in range(1, stations + 1):
#         rainfall = int(input("Enter rainfall: "))
#         day_total += rainfall

#     print("Day", i, "total:", day_total)


# # Question-110: Largest of Several Numbers in Each Group
# groups = int(input("Enter number of groups: "))
# K = int(input("Enter numbers per group: "))

# for i in range(1, groups + 1):
#     largest = int(input("Enter a number: "))

#     for j in range(1, K):
#         number = int(input("Enter a number: "))

#         if number > largest:
#             largest = number

#     print(largest)


# # Question-111: Sum of Numbers by Group and Position
# a = int(input("Enter first number of group 1: "))
# b = int(input("Enter second number of group 1: "))
# c = int(input("Enter third number of group 1: "))

# d = int(input("Enter first number of group 2: "))
# e = int(input("Enter second number of group 2: "))
# f = int(input("Enter third number of group 2: "))

# print("Group sums:", a + b + c, d + e + f)
# print("Position sums:", a + d, b + e, c + f)


# # Question-112: Number Pair Comparison Table
# N = int(input("Enter N: "))

# for i in range(1, N + 1):
#     for j in range(1, N + 1):
#         print(i + j, end=" ")

#     print()


# # Question-113: Count Zeroes in a Number Sequence
# N = int(input("Enter how many numbers: "))
# count = 0

# for i in range(N):
#     number = int(input("Enter a number: "))

#     if number == 0:
#         count += 1

# print(count)


# # Question-114: Print Row and Column Coordinates
# R = int(input("Enter number of rows: "))
# C = int(input("Enter number of columns: "))

# for i in range(R):
#     for j in range(C):
#         print("(", i, ", ", j, ")", sep="", end=" ")

#     print()


# # Question-115: Find Every Occurrence of a Substring
# text = input("Enter text: ")
# pattern = input("Enter pattern: ")
# found = False

# for i in range(len(text) - len(pattern) + 1):
#     match = True

#     for j in range(len(pattern)):
#         if text[i + j] != pattern[j]:
#             match = False
#             break

#     if match:
#         print(i, end=" ")
#         found = True

# if not found:
#     print("No match")


# # Question-116: Count Matching Character Pairs
# s = input("Enter a string: ")
# count = 0

# for i in range(len(s)):
#     for j in range(i + 1, len(s)):
#         if s[i] == s[j]:
#             count += 1

# print(count)


# # Question-117: Check Whether Two Strings Are Anagrams
# first = input("Enter first string: ")
# second = input("Enter second string: ")

# if len(first) != len(second):
#     print(False)
# else:
#     anagram = True

#     for i in range(len(first)):
#         count1 = 0
#         count2 = 0

#         for j in range(len(first)):
#             if first[i] == first[j]:
#                 count1 += 1

#             if first[i] == second[j]:
#                 count2 += 1

#         if count1 != count2:
#             anagram = False
#             break

#     print(anagram)


# # Question-118: Print Character Frequency Without a Dictionary
# s = input("Enter a string: ")

# for i in range(len(s)):
#     count = 0

#     for j in range(len(s)):
#         if s[i] == s[j]:
#             count += 1

#     if s.find(s[i]) == i:
#         print(s[i] + ":", count)


# # Question-119: Find Repeated Adjacent Characters
# s = input("Enter a string: ")

# if len(s) > 0:
#     current = s[0]
#     count = 1

#     for i in range(1, len(s)):
#         if s[i] == current:
#             count += 1
#         else:
#             if count >= 2:
#                 print(current + ":", count)

#             current = s[i]
#             count = 1

#     if count >= 2:
#         print(current + ":", count)


# # Question-120: Compare Two Words Position by Position
# first = input("Enter first word: ")
# second = input("Enter second word: ")
# count = 0

# for i in range(len(first)):
#     if first[i] != second[i]:
#         count += 1

# print(count)
