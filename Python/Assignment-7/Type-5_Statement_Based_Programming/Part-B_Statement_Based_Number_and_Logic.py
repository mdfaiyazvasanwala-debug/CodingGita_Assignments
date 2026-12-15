# Question-91: Print the Fibonacci Series up to a Limit
n = int(input("Enter N: "))
a = 0
b = 1

while a <= n:
    print(a, end=" ")
    next_value = a + b
    a = b
    b = next_value

print()


# ============================================================

# Question-92: Print All Prime Numbers up to N
n = int(input("Enter N: "))
number = 2

while number <= n:
    is_prime = True
    i = 2

    while i * i <= number:
        if number % i == 0:
            is_prime = False
        i += 1

    if is_prime:
        print(number, end=" ")
    number += 1

print()


# ============================================================

# Question-93: Print All Armstrong Numbers up to N
n = int(input("Enter N: "))
number = 0

while number <= n:
    # count the digits of number (0 has one digit)
    temp = number
    digits = 0
    done = False
    while not done:
        digits += 1
        temp //= 10
        if temp == 0:
            done = True

    # add digit ** digits for every digit
    temp = number
    total = 0
    done = False
    while not done:
        total += (temp % 10) ** digits
        temp //= 10
        if temp == 0:
            done = True

    if total == number:
        print(number, end=" ")
    number += 1

print()


# ============================================================

# Question-94: Print All Perfect Numbers up to N
n = int(input("Enter N: "))
number = 1

while number <= n:
    total = 0
    i = 1

    while i < number:
        if number % i == 0:
            total += i
        i += 1

    if total == number:
        print(number, end=" ")
    number += 1

print()


# ============================================================

# Question-95: Find All Pairs Whose Sum Is N
n = int(input("Enter N: "))
a = 1

while a < n - a:
    print(a, "+", n - a)
    a += 1


# ============================================================

# Question-96: Print All Two-Digit Numbers with a Given Digit Sum
s = int(input("Enter S: "))
number = 10

while number <= 99:
    temp = number
    digit_sum = 0

    while temp > 0:
        digit_sum += temp % 10
        temp //= 10

    if digit_sum == s:
        print(number, end=" ")
    number += 1

print()


# ============================================================

# Question-97: Find All Common Divisors of Two Numbers
a = int(input("Enter A: "))
b = int(input("Enter B: "))
i = 1

while i <= a and i <= b:
    if a % i == 0 and b % i == 0:
        print(i, end=" ")
    i += 1

print()


# ============================================================

# Question-98: Find Prime Factor Pairs
n = int(input("Enter N: "))
found = False
a = 2

while a * a <= n:
    if n % a == 0:
        b = n // a

        a_prime = True
        i = 2
        while i * i <= a:
            if a % i == 0:
                a_prime = False
            i += 1

        b_prime = True
        i = 2
        while i * i <= b:
            if b % i == 0:
                b_prime = False
            i += 1

        if a_prime and b_prime:
            print(a, "*", b)
            found = True
    a += 1

if not found:
    print("No prime factor pair")
