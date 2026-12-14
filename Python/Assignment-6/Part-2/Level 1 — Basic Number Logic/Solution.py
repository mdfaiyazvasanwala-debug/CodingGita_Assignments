
# Question-66: Count Digits
# n = int(input("Enter a number: "))
# count = len(str(abs(n)))
# print("Number of digits:", count)


# # Question-67: Sum of Digits
# n = int(input("Enter a number: "))
# total = 0

# for digit in str(abs(n)):
#     total += int(digit)

# print("Sum of digits:", total)


# # Question-68: Product of Digits
# n = int(input("Enter a number: "))
# product = 1

# for digit in str(abs(n)):
#     product *= int(digit)

# print("Product of digits:", product)


# # Question-69: Reverse a Number
# n = int(input("Enter a number: "))
# reverse = ""

# for digit in str(abs(n)):
#     reverse = digit + reverse

# print("Reverse number:", int(reverse))


# # Question-70: Palindrome Number
# n = int(input("Enter a number: "))
# original = str(abs(n))
# reverse = original[::-1]

# print(original == reverse)


# # Question-71: Prime Number
# n = int(input("Enter a number: "))
# is_prime = True

# if n < 2:
#     is_prime = False
# else:
#     for i in range(2, n):
#         if n % i == 0:
#             is_prime = False

# print(is_prime)


# # Question-72: Primes from 1 to N
# n = int(input("Enter N: "))

# for num in range(2, n + 1):
#     is_prime = True

#     for i in range(2, num):
#         if num % i == 0:
#             is_prime = False

#     if is_prime:
#         print(num, end=" ")

# print()


# # Question-73: First N Fibonacci Numbers
# n = int(input("Enter N: "))
# a = 0
# b = 1

# for i in range(n):
#     print(a, end=" ")
#     c = a + b
#     a = b
#     b = c

# print()


# # Question-74: GCD of Two Numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# gcd = 1

# for i in range(1, min(a, b) + 1):
#     if a % i == 0 and b % i == 0:
#         gcd = i

# print("GCD:", gcd)


# # Question-75: LCM of Two Numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# for i in range(max(a, b), a * b + 1):
#     if i % a == 0 and i % b == 0:
#         lcm = i
#         break

# print("LCM:", lcm)
