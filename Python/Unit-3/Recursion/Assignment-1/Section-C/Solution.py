# Question-12

# def reverse_text(text):
#     if text == "":
#         return ""
#     return text[-1] + reverse_text(text[:-1])
# print(reverse_text("cat"))

# Question-13

# def fibonacci(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(0))  # 0
# print(fibonacci(1))  # 1
# print(fibonacci(6))  # 8


# Question-14

# def max_digit(n):
#     if n<10:
#         return n

#     last_digit = n%10
#     max_rest = max_digit(n//10)

#     if last_digit > max_rest:
#         return last_digit
#     else:
#         return max_rest

# print(max_digit(4729))
# print(max_digit(555))
# print(max_digit(0))


# Question-15

# Answer: mystery(4) returns 3

