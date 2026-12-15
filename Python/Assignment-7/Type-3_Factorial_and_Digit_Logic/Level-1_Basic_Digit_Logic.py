# Question-41: Count the Digits
n = int(input("Enter N: "))
count = 0
done = False

# do-while style loop so that 0 is counted as one digit
while not done:
    count += 1
    n //= 10
    if n == 0:
        done = True

print(count)


# ============================================================

# Question-42: Find the Sum of Digits
n = int(input("Enter N: "))
total = 0

while n > 0:
    total += n % 10
    n //= 10

print(total)


# ============================================================

# Question-43: Reverse a Number
n = int(input("Enter N: "))
reverse = 0

while n > 0:
    reverse = reverse * 10 + n % 10
    n //= 10

print(reverse)


# ============================================================

# Question-44: Find the Product of Digits
n = int(input("Enter N: "))
product = 1

if n == 0:
    product = 0

while n > 0:
    product *= n % 10
    n //= 10

print(product)


# ============================================================

# Question-45: Print Digits from Right to Left
n = int(input("Enter N: "))

while n > 0:
    print(n % 10)
    n //= 10
