# Question-56: Print Factorial Values from 1! to N!
n = int(input("Enter N: "))
factorial = 1
i = 1

while i <= n:
    factorial *= i
    print(factorial)
    i += 1


# ============================================================

# Question-57: Check Whether a Number Is a Factorial Value
n = int(input("Enter N: "))
factorial = 1
i = 1

while factorial < n:
    i += 1
    factorial *= i

if factorial == n:
    print("Yes")
else:
    print("No")


# ============================================================

# Question-58: Find the Largest Factorial Not Greater Than N
n = int(input("Enter N: "))
factorial = 1
i = 1

while factorial * (i + 1) <= n:
    i += 1
    factorial *= i

print(factorial)
