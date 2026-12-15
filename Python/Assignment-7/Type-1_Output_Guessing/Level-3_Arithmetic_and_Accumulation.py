# Question-9: Add the Counter Values
i = 1
total = 0

while i <= 4:
    total += i
    i += 1

print(total)

# Output:
# 10


# ============================================================

# Question-10: Multiply During Each Iteration
n = 1
result = 1

while n <= 4:
    result *= 2
    n += 1

print(result)

# Output:
# 16


# ============================================================

# Question-11: Use the Remainder Operator
n = 11

while n > 0:
    print(n % 3, end=" ")
    n -= 4

print()

# Output:
# 2 1 0


# ============================================================

# Question-12: Integer Division
number = 583

while number > 0:
    print(number // 10, end=" ")
    number //= 10

print()

# Output:
# 58 5 0
