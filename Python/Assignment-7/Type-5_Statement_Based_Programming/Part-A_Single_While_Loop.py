# Question-79: Check Whether a Number Is Prime
n = int(input("Enter N: "))
is_prime = n >= 2
i = 2

while i * i <= n and is_prime:
    if n % i == 0:
        is_prime = False
    i += 1

if is_prime:
    print("Prime")
else:
    print("Not Prime")


# ============================================================

# Question-80: Find the HCF (GCD) of Two Numbers
a = int(input("Enter A: "))
b = int(input("Enter B: "))

while b != 0:
    remainder = a % b
    a = b
    b = remainder

print(a)


# ============================================================

# Question-81: Find the LCM of Two Numbers
a = int(input("Enter A: "))
b = int(input("Enter B: "))
multiple = a if a > b else b

while multiple % a != 0 or multiple % b != 0:
    multiple += 1

print(multiple)


# ============================================================

# Question-82: Check Whether a Number Is Perfect
n = int(input("Enter N: "))
total = 0
i = 1

while i < n:
    if n % i == 0:
        total += i
    i += 1

if n > 1 and total == n:
    print("Perfect")
else:
    print("Not Perfect")


# ============================================================

# Question-83: Check Whether a Number Is a Strong Number
n = int(input("Enter N: "))
original = n
total = 0
done = False

while not done:
    digit = n % 10

    # factorial of a single digit, found without another loop
    if digit <= 1:
        fact = 1
    elif digit == 2:
        fact = 2
    elif digit == 3:
        fact = 6
    elif digit == 4:
        fact = 24
    elif digit == 5:
        fact = 120
    elif digit == 6:
        fact = 720
    elif digit == 7:
        fact = 5040
    elif digit == 8:
        fact = 40320
    else:
        fact = 362880

    total += fact
    n //= 10
    if n == 0:
        done = True

if total == original:
    print("Strong")
else:
    print("Not Strong")


# ============================================================

# Question-84: Check Whether a Number Is an Armstrong Number
n = int(input("Enter N: "))

# number of digits found with comparisons (so only one while loop is needed)
digits = 1
if n >= 10:
    digits = 2
if n >= 100:
    digits = 3
if n >= 1000:
    digits = 4
if n >= 10000:
    digits = 5
if n >= 100000:
    digits = 6
if n >= 1000000:
    digits = 7
if n >= 10000000:
    digits = 8
if n >= 100000000:
    digits = 9
if n >= 1000000000:
    digits = 10

temp = n
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")


# ============================================================

# Question-85: Convert a Decimal Number to Binary
n = int(input("Enter N: "))
binary = 0
place = 1

if n == 0:
    print(0)
else:
    while n > 0:
        binary += (n % 2) * place
        place *= 10
        n //= 2
    print(binary)


# ============================================================

# Question-86: Find the Sum of a Number's Divisors
n = int(input("Enter N: "))
total = 0
i = 1

while i <= n:
    if n % i == 0:
        total += i
    i += 1

print(total)
