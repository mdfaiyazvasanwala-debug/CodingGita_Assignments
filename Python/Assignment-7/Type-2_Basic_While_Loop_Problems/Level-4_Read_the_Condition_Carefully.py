# Question-36: Count Down by Two
n = int(input("Enter N: "))

while n >= 2:
    print(n)
    n -= 2


# ============================================================

# Question-37: Repeatedly Divide by Two
n = int(input("Enter N: "))

while n > 0:
    n //= 2
    print(n)


# ============================================================

# Question-38: Count How Many Steps Are Needed
n = int(input("Enter N: "))
steps = 0

while n > 0:
    n -= 3
    steps += 1

print(steps)


# ============================================================

# Question-39: Save Until the Target Is Reached
saved = int(input("Enter SAVED: "))
daily_amount = int(input("Enter DAILY_AMOUNT: "))
target = int(input("Enter TARGET: "))
days = 0

while saved < target:
    saved += daily_amount
    days += 1

print(days)


# ============================================================

# Question-40: Print a Number Sequence in Reverse Steps
start = int(input("Enter START: "))
step = int(input("Enter STEP: "))
value = start

while value >= 0:
    print(value)
    value -= step
