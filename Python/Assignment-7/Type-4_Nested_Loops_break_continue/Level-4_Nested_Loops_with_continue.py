# Question-73: Skip One Inner-Loop Value
i = 1

while i <= 2:
    j = 0

    while j < 4:
        j += 1

        if j == 2:
            continue

        print(i, j)

    i += 1

# Output:
# 1 1
# 1 3
# 1 4
# 2 1
# 2 3
# 2 4


# ============================================================

# Question-74: Continue After Updating the Counter
i = 1

while i <= 5:
    i += 1

    if i == 3:
        continue

    print(i, end=" ")

print()

# Output:
# 2 4 5 6


# ============================================================

# Question-75: Continue in the Inner Loop
i = 1

while i <= 3:
    j = 0

    while j < 3:
        j += 1

        if j == 2:
            continue

        print(j, end=" ")

    print("Row")
    i += 1

# Output:
# 1 3 Row
# 1 3 Row
# 1 3 Row


# ============================================================

# Question-76: continue Does Not Skip the Whole Outer Loop
i = 1

while i <= 3:
    j = 1

    while j <= 3:
        if j == i:
            j += 1
            continue

        print(i, j)
        j += 1

    i += 1

# Output:
# 1 2
# 1 3
# 2 1
# 2 3
# 3 1
# 3 2
