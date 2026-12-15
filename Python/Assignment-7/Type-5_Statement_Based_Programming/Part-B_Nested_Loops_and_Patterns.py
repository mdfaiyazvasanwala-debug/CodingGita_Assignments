# Question-87: Print a Number Triangle
n = int(input("Enter N: "))
i = 1

while i <= n:
    j = 1

    while j <= i:
        if j == i:
            print(j)
        else:
            print(j, end=" ")
        j += 1

    i += 1


# ============================================================

# Question-88: Print a Hollow Rectangle
r = int(input("Enter R: "))
c = int(input("Enter C: "))
i = 1

while i <= r:
    j = 1

    while j <= c:
        if i == 1 or i == r or j == 1 or j == c:
            ch = "*"
        else:
            ch = " "

        if j == c:
            print(ch, end="")
        else:
            print(ch, end=" ")
        j += 1

    print()
    i += 1


# ============================================================

# Question-89: Print a Right-Aligned Triangle
n = int(input("Enter N: "))
i = 1

while i <= n:
    spaces = 1

    while spaces <= n - i:
        print("  ", end="")
        spaces += 1

    j = 1

    while j <= i:
        if j == i:
            print("*", end="")
        else:
            print("*", end=" ")
        j += 1

    print()
    i += 1


# ============================================================

# Question-90: Print a Multiplication Grid
n = int(input("Enter N: "))
i = 1

while i <= n:
    j = 1

    while j <= n:
        if j == n:
            print(i * j)
        else:
            print(i * j, end=" ")
        j += 1

    i += 1
