# Question-52: Check Whether a Number Is a Palindrome
n = int(input("Enter N: "))
original = n
reverse = 0

while n > 0:
    reverse = reverse * 10 + n % 10
    n //= 10

if reverse == original:
    print("Palindrome")
else:
    print("Not Palindrome")


# ============================================================

# Question-53: Count How Many Times a Digit Appears
n = int(input("Enter N: "))
d = int(input("Enter D: "))
count = 0
done = False

while not done:
    if n % 10 == d:
        count += 1
    n //= 10
    if n == 0:
        done = True

print(count)


# ============================================================

# Question-54: Check Whether All Digits Are the Same
n = int(input("Enter N: "))
last = n % 10
same = True

while n > 0:
    if n % 10 != last:
        same = False
    n //= 10

if same:
    print("Yes")
else:
    print("No")


# ============================================================

# Question-55: Compare the Sum of First and Last Digits with the Middle Digits Sum
n = int(input("Enter N (at least 3 digits): "))
last = n % 10
first = 0
total = 0

while n > 0:
    digit = n % 10
    total += digit
    first = digit        # after the loop this holds the leftmost digit
    n //= 10

edge_sum = first + last
print("First and last digits sum:", edge_sum)
print("Middle digits sum:", total - edge_sum)
