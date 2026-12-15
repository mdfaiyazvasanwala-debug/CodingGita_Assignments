# Question-26: Multiplication Table
n = int(input("Enter N: "))
i = 1

while i <= 10:
    print(f"{n} x {i} = {n * i}")
    i += 1


# ============================================================

# Question-27: Count by a Given Step
start = int(input("Enter START: "))
step = int(input("Enter STEP: "))
count = 0
value = start

while count < 5:
    print(value)
    value += step
    count += 1


# ============================================================

# Question-28: Sum of Numbers from 1 to N
n = int(input("Enter N: "))
i = 1
total = 0

while i <= n:
    total += i
    i += 1

print(total)


# ============================================================

# Question-29: Sum of Even Numbers up to N
n = int(input("Enter N: "))
i = 2
total = 0

while i <= n:
    total += i
    i += 2

print(total)


# ============================================================

# Question-30: Sum of Odd Numbers up to N
n = int(input("Enter N: "))
i = 1
total = 0

while i <= n:
    total += i
    i += 2

print(total)
