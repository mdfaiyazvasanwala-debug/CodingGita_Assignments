
# # Question-1: 

# def print_message(message, n):
#     if n == 0:
#         return
#     print(message)
#     print_message(message, n - 1)

# print("Q1:")
# print_message("Hello", 3)


# # Question-2: 

# def even_numbers(n, current=2):
#     if current > n:
#         return
#     print(current, end=" ")
#     even_numbers(n, current + 2)

# print("\nQ2:")
# even_numbers(10)
# print()


# # Question-3: 

# def sum_odd(n):
#     if n <= 0:
#         return 0
#     if n % 2 == 0:
#         return sum_odd(n - 1)
#     return n + sum_odd(n - 2)

# print("Q3:", sum_odd(7))


# # Question-4:

# def count_digit(number, target):
#     if number == 0:
#         return 0
#     if number % 10 == target:
#         return 1 + count_digit(number // 10, target)
#     return count_digit(number // 10, target)

# print("Q4:", count_digit(52525, 5))


# # Question-5: 

# def product_digits(n):
#     if n < 10:
#         return n
#     return (n % 10) * product_digits(n // 10)

# print("Q5:", product_digits(234))


# # Question-6: 

# def first_digit(n):
#     if n < 10:
#         return n
#     return first_digit(n // 10)

# print("Q6:", first_digit(5837))


# # Question-7: 

# def contains_digit(number, target):
#     if number == 0:
#         return target == 0
#     if number % 10 == target:
#         return True
#     return contains_digit(number // 10, target)

# print("Q7:", contains_digit(4826, 8))


# # Question-8: 

# def string_length(s, index=0):
#     if index == len(s):
#         return 0
#     return 1 + string_length(s, index + 1)

# print("Q8:", string_length("coding"))


# # Question-9: 

# def count_vowels(s, index=0):
#     if index == len(s):
#         return 0
#     if s[index] in "aeiou":
#         return 1 + count_vowels(s, index + 1)
#     return count_vowels(s, index + 1)

# print("Q9:", count_vowels("education"))


# # Question-10: 

# def is_palindrome(word):

#     def check(left, right):
#         if left >= right:
#             return True
#         if word[left] != word[right]:
#             return False
#         return check(left + 1, right - 1)

#     return check(0, len(word) - 1)

# print("Q10:", is_palindrome("level"))
