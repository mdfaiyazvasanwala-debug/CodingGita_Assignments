# Question-59: Two Loops, Two Values
i = 1

while i <= 2:
    j = 1

    while j <= 3:
        print(i, j)
        j += 1

    i += 1

# Output:
# 1 1
# 1 2
# 1 3
# 2 1
# 2 2
# 2 3


# ============================================================

# Question-60: Print Values on the Same Line
i = 1

while i <= 3:
    j = 1

    while j <= 2:
        print(j, end=" ")
        j += 1

    print()
    i += 1

# Output:
# 1 2
# 1 2
# 1 2


# ============================================================

# Question-61: Different Inner Loop Limits
i = 1

while i <= 3:
    j = 1

    while j <= i:
        print("*", end=" ")
        j += 1

    print()
    i += 1

# Output:
# *
# * *
# * * *


# ============================================================

# Question-62: Outer Value Changes the Inner Starting Point
i = 1

while i <= 3:
    j = i

    while j <= 3:
        print(j, end=" ")
        j += 1

    print()
    i += 1

# Output:
# 1 2 3
# 2 3
# 3


# ============================================================

# Question-63: Print After the Inner Loop
i = 1

while i <= 3:
    j = 1

    while j <= 2:
        print(j, end=" ")
        j += 1

    print("End")
    i += 1

# Output:
# 1 2 End
# 1 2 End
# 1 2 End
