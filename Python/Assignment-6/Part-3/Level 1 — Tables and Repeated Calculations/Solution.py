
# # Part 3 - Level 1: Tables and Repeated Calculations


# # Question-96: Multiplication Tables from 1 to N
# n = int(input("Enter N: "))
# k = int(input("Enter K: "))

# for i in range(1, n + 1):
#     for j in range(1, k + 1):
#         print(i, "x", j, "=", i * j)


# # Question-97: Number and Its Divisors
# n = int(input("Enter N: "))

# for i in range(1, n + 1):
#     print(i, end=": ")

#     for j in range(1, i + 1):
#         if i % j == 0:
#             print(j, end=" ")

#     print()


# # Question-98: Count Divisors for Every Number
# n = int(input("Enter N: "))

# for i in range(1, n + 1):
#     count = 0

#     for j in range(1, i + 1):
#         if i % j == 0:
#             count += 1

#     print(i, ":", count)


# # Question-99: Perfect Numbers in a Range
# n = int(input("Enter N: "))

# for i in range(1, n + 1):
#     total = 0

#     for j in range(1, i):
#         if i % j == 0:
#             total += j

#     if total == i:
#         print(i)


# # Question-100: Prime Numbers in a Range
# n = int(input("Enter N: "))

# for i in range(2, n + 1):
#     is_prime = True

#     for j in range(2, i):
#         if i % j == 0:
#             is_prime = False
#             break

#     if is_prime:
#         print(i, end=" ")

# print()
