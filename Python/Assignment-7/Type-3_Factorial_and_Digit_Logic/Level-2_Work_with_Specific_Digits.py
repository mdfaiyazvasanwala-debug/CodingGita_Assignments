# Question-46: Find the First and Last Digit
n = int(input("Enter N: "))
last = n % 10
first = n

while first >= 10:
    first //= 10

print("First digit:", first)
print("Last digit:", last)


# ============================================================

# Question-47: Count Even Digits
n = int(input("Enter N: "))
count = 0
done = False

while not done:
    if (n % 10) % 2 == 0:
        count += 1
    n //= 10
    if n == 0:
        done = True

print(count)


# ============================================================

# Question-48: Count Odd Digits
n = int(input("Enter N: "))
count = 0
done = False

while not done:
    if (n % 10) % 2 == 1:
        count += 1
    n //= 10
    if n == 0:
        done = True

print(count)


# ============================================================

# Question-49: Find the Sum of Even Digits
n = int(input("Enter N: "))
total = 0

while n > 0:
    digit = n % 10
    if digit % 2 == 0:
        total += digit
    n //= 10

print(total)


# ============================================================

# Question-50: Find the Largest Digit
n = int(input("Enter N: "))
largest = 0

while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    n //= 10

print(largest)


# ============================================================

# Question-51: Find the Smallest Digit
n = int(input("Enter N: "))
smallest = 9
done = False

while not done:
    digit = n % 10
    if digit < smallest:
        smallest = digit
    n //= 10
    if n == 0:
        done = True

print(smallest)
