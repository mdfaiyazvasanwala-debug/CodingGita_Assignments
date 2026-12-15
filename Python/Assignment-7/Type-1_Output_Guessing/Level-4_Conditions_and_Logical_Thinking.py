# Question-13: Print Only When a Condition Is True
i = 1

while i <= 6:
    if i % 2 == 0:
        print(i, end=" ")
    i += 1

print()

# Output:
# 2 4 6


# ============================================================

# Question-14: A Conditional Expression Inside a Loop
n = 1

while n <= 5:
    print("Even" if n % 2 == 0 else "Odd", end=" ")
    n += 1

print()

# Output:
# Odd Even Odd Even Odd


# ============================================================

# Question-15: The Condition Changes Inside the Loop
x = 1

while x < 10:
    print(x, end=" ")
    x *= 2

print()

# Output:
# 1 2 4 8


# ============================================================

# Question-16: A Tricky Starting Value
i = 5

while i > 0:
    print(i, end=" ")
    i -= 2

print("Stop:", i)

# Output:
# 5 3 1 Stop: -1
