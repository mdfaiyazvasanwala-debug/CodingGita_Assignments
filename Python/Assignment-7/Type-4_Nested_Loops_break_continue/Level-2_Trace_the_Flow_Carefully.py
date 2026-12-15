# Question-64: Print After Both Loops
i = 1

while i <= 2:
    j = 1

    while j <= 2:
        print(i + j)
        j += 1

    i += 1

print("Finished")

# Output:
# 2
# 3
# 3
# 4
# Finished


# ============================================================

# Question-65: Two Separate while Loops
i = 1

while i <= 2:
    print("A", i)
    i += 1

j = 1

while j <= 3:
    print("B", j)
    j += 1

# Output:
# A 1
# A 2
# B 1
# B 2
# B 3


# ============================================================

# Question-66: Inner Counter Is Not Reset
i = 1
j = 1

while i <= 3:
    while j <= 2:
        print(i, j)
        j += 1

    i += 1

# Output:
# 1 1
# 1 2


# ============================================================

# Question-67: Update the Outer Variable After the Inner Loop
i = 1

while i <= 3:
    j = 1

    while j <= 2:
        print(i, end="")
        j += 1

    print()
    i += 2

# Output:
# 11
# 33


# ============================================================

# Question-68: Inner Loop Depends on the Outer Variable
i = 1

while i <= 3:
    j = 1

    while j < i:
        print(j, end=" ")
        j += 1

    print("X")
    i += 1

# Output:
# X
# 1 X
# 1 2 X
