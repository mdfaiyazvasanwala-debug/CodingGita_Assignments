# Question-31: Calculate the Total Cost
price = int(input("Enter PRICE: "))
quantity = int(input("Enter QUANTITY: "))
total = 0
i = 0

while i < quantity:
    total += price
    i += 1

print(total)


# ============================================================

# Question-32: Calculate Total Savings
daily_saving = int(input("Enter DAILY_SAVING: "))
days = int(input("Enter DAYS: "))
total = 0
day = 0

while day < days:
    total += daily_saving
    day += 1

print(total)


# ============================================================

# Question-33: Calculate a Number Raised to a Power
base = int(input("Enter BASE: "))
power = int(input("Enter POWER: "))
result = 1
i = 0

while i < power:
    result *= base
    i += 1

print(result)


# ============================================================

# Question-34: Calculate Factorial
n = int(input("Enter N: "))
result = 1
i = 1

while i <= n:
    result *= i
    i += 1

print(result)


# ============================================================

# Question-35: Find the Sum from START to END
start = int(input("Enter START: "))
end = int(input("Enter END: "))
total = 0
i = start

while i <= end:
    total += i
    i += 1

print(total)
