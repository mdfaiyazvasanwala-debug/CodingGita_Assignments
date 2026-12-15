# Question-69: Break the Inner Loop
i = 1

while i <= 3:
    j = 1

    while j <= 4:
        if j == 3:
            break

        print(i, j)
        j += 1

    i += 1

# Output:
# 1 1
# 1 2
# 2 1
# 2 2
# 3 1
# 3 2


# ============================================================

# Question-70: Break After Printing a Value
i = 1

while i <= 2:
    j = 1

    while j <= 4:
        print(j, end=" ")

        if j == 2:
            break

        j += 1

    print("|")
    i += 1

# Output:
# 1 2 |
# 1 2 |


# ============================================================

# Question-71: Break Condition Is Never Reached
i = 1

while i <= 2:
    j = 1

    while j <= 2:
        if j == 5:
            break

        print(i, j)
        j += 1

    i += 1

# Output:
# 1 1
# 1 2
# 2 1
# 2 2


# ============================================================

# Question-72: break Does Not Stop the Outer Loop
i = 1

while i <= 3:
    j = 1

    while j <= 3:
        if j == 2:
            break

        print(i, j)
        j += 1

    print("Next row")
    i += 1

# Output:
# 1 1
# Next row
# 2 1
# Next row
# 3 1
# Next row
