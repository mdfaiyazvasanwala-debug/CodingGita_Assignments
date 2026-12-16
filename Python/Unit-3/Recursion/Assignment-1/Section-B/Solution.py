
# Question-5

# def countdown(n):
#     if n ==0:
#         print("Done!")
#         return
#     print(n)
#     countdown(n-1)

# countdown(3)


# Question-6

# def count_up(n):
#     if n == 0:
#         return
#     count_up(n-1)
#     print(n)
# count_up(4)


# Question-7

# def sum(n):
#     if n ==0:
#         return 0
#     return n + sum(n-1)
# print(sum(5))
# print(sum(0))


# Question-8

# def factorial(n):
#     if n==0:
#         return 1
#     return n * factorial(n-1)
# print(factorial(4))
# print(factorial(0))

# Question-9

# def digit_sum(n):
#     if n == 0:
#         return 0
#     return (n % 10) +digit_sum(n//10)
# print(digit_sum(583))
# print(digit_sum(7))
# print(digit_sum(0))


# Question-10

# def power(base , exponent):
#     if exponent == 0:
#         return 1
#     return base *power(base,exponent-1) 
# print(power(2,5))


# Question-11

def count_digits(n):
    if n == 0:
        return 1
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)

print(count_digits(5382))  # 4
print(count_digits(6))     # 1
print(count_digits(0))     # 1

