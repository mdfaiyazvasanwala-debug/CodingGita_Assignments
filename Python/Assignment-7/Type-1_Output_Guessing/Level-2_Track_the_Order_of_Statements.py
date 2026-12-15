# Question-5: Update Before Printing
i = 1

while i <= 4:
    i += 1
    print(i, end=" ")

print()

# Output:
# 2 3 4 5


# ============================================================

# Question-6: Print After the Loop
n = 1

while n <= 3:
    print(n, end=" ")
    n += 1

print("Done")

# Output:
# 1 2 3 Done


# ============================================================

# Question-7: Two Updates in One Iteration
x = 1

while x < 10:
    print(x, end=" ")
    x += 2
    x += 1

print()

# Output:
# 1 4 7


# ============================================================

# Question-8: Change the Variable Before Checking Again
value = 10

while value > 0:
    value -= 3
    print(value, end=" ")

print()

# Output:
# 7 4 1 -2
