# Question-1

# def sum(n,position=1):
#     if n == 0:
#         return 0
#     digit = n%10
#     if (position%2==0):
#         return digit + sum(n//10 , position+1)
#     else:
#         return sum(n//10 , position+1)

# print(sum(583246))


# Question-2

# def reverse_number(n, rev=0):
#     if n == 0:
#         return rev

#     return reverse_number(n // 10, rev * 10 + (n % 10))

# print(reverse_number(4827))  # 7284

# Question-3

# def is_palindrome(text, left=0, right=None):
#     if right is None:
#         right = len(text) - 1

#     if left >= right:
#         return True

#     if text[left] != text[right]:
#         return False

#     return is_palindrome(text, left + 1, right - 1)

# print(is_palindrome("level"))  # True

# Question-4: 

# def count_char(s, ch):
#     if s == "":
#         return 0
#     if s[0] == ch:
#         return 1 + count_char(s[1:], ch)
#     return count_char(s[1:], ch)

# print("Q4:", count_char("programming", "m"))


# # Question-5:

# def gcd(a, b):
#     if b == 0:
#         return a
#     return gcd(b, a % b)

# print("Q5:", gcd(48, 18))


# # Question-6: 

# def is_prime(n, divisor=2):
#     if divisor * divisor > n:
#         return True
#     if n % divisor == 0:
#         return False
#     return is_prime(n, divisor + 1)

# print("Q6:", is_prime(29))


# # Question-7: 

# def remove_char(s, ch):
#     if s == "":
#         return ""
#     if s[0] == ch:
#         return remove_char(s[1:], ch)
#     return s[0] + remove_char(s[1:], ch)

# print("Q7:", remove_char("mississippi", "s"))


# # Question-8: 

# def to_binary(n):
#     if n == 0:
#         return "0"
#     if n == 1:
#         return "1"
#     return to_binary(n // 2) + str(n % 2)

# print("Q8:", to_binary(13))


# # Question-9:

# def only_digits(s):
#     if s == "":
#         return True
#     if s[0] < '0' or s[0] > '9':
#         return False
#     return only_digits(s[1:])

# print("Q9:", only_digits("50291"))


# # Question-10: 

# def digital_root(n):
#     if n < 10:
#         return n

#     def add_digits(n):
#         if n == 0:
#             return 0
#         return n % 10 + add_digits(n // 10)

#     return digital_root(add_digits(n))

# print("Q10:", digital_root(9875))



