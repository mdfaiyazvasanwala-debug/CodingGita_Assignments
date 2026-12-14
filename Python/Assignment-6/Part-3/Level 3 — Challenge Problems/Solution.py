# # Question-121: Print All Pythagorean Triples up to N
# N = int(input("Enter N: "))

# for c in range(3, N + 1):
#     for a in range(1, c):
#         for b in range(a + 1, c):
#             if a * a + b * b == c * c:
#                 print(a, b, c)


# # Question-122: Find Numbers Equal to the Sum of Their Proper Divisors
# N = int(input("Enter N: "))

# for number in range(2, N + 1):
#     total = 0

#     for i in range(1, number):
#         if number % i == 0:
#             total += i

#     if total == number:
#         print(number)


# # Question-123: Print Unique Products in Increasing Factor Order
# N = int(input("Enter N: "))

# for i in range(1, N + 1):
#     for j in range(i, N + 1):
#         product = i * j
#         found = False

#         for a in range(1, N + 1):
#             for b in range(a, N + 1):
#                 if (a < i or (a == i and b < j)):
#                     if a * b == product:
#                         found = True

#         if not found:
#             print(product, end=" ")

# print()


# # Question-124: Find All Pairs of Prime Numbers with a Given Sum
# N = int(input("Enter an even number: "))

# for a in range(2, N // 2 + 1):
#     b = N - a

#     prime1 = True
#     prime2 = True

#     for i in range(2, a):
#         if a % i == 0:
#             prime1 = False

#     for i in range(2, b):
#         if b % i == 0:
#             prime2 = False

#     if prime1 and prime2:
#         print(a, b)


# # Question-125: Check a Magic-Sum Pattern
# N = int(input("Enter an odd number: "))
# all_row_sums = ""

# for i in range(1, N + 1):
#     row_sum = 0

#     for j in range(1, N + 1):
#         value = i + j
#         print(value, end=" ")
#         row_sum += value

#     print()

#     all_row_sums += str(row_sum) + " "

# print("Row sums:", all_row_sums)


# # Question-126: Count Peaks in a Number Sequence
# N = int(input("Enter how many numbers: "))
# count = 0

# if N >= 3:
#     previous = int(input("Enter a number: "))
#     current = int(input("Enter a number: "))

#     for i in range(2, N):
#         next_number = int(input("Enter a number: "))

#         if current > previous and current > next_number:
#             count += 1

#         previous = current
#         current = next_number

# print(count)


# # Question-127: Find Repeated Digit Sums
# number = input("Enter a number: ")
# found = False

# for i in range(len(number)):
#     for j in range(i + 1, len(number)):
#         for k in range(len(number)):
#             for l in range(k + 1, len(number)):

#                 if i != k and i != l and j != k and j != l:
#                     if int(number[i]) + int(number[j]) == int(number[k]) + int(number[l]):
#                         found = True

# if found:
#     print("Repeated pair sums exist")
# else:
#     print("No repeated pair sums")


# # Question-128: Number Pattern from Row and Column
# N = int(input("Enter N: "))

# for i in range(1, N + 1):
#     for j in range(1, N + 1):
#         print(abs(i - j), end=" ")

#     print()


# # Question-129: Compare Digits with Their Neighbours
# number = input("Enter a number: ")
# count = 0

# for i in range(1, len(number) - 1):
#     if number[i] > number[i - 1] and number[i] > number[i + 1]:
#         count += 1

# print(count)


# # Question-130: Count Increasing Digit Pairs
# number = input("Enter a number: ")
# count = 0

# for i in range(len(number)):
#     for j in range(i + 1, len(number)):
#         if number[i] < number[j]:
#             count += 1

# print(count)


# # Question-131: Character Frequency Compression Without a Dictionary
# s = input("Enter a string: ")

# for i in range(len(s)):
#     count = 0

#     for j in range(len(s)):
#         if s[i] == s[j]:
#             count += 1

#     if s.find(s[i]) == i:
#         print(s[i] + str(count), end="")

# print()
