# Question-17: Build a String Repeatedly
i = 1
result = ""

while i <= 4:
    result += "A"
    print(result)
    i += 1

# Output:
# A
# AA
# AAA
# AAAA


# ============================================================

# Question-18: A String Variable Changes Each Time
word = "PY"

while len(word) < 6:
    print(word)
    word += "T"

print(word)

# Output:
# PY
# PYT
# PYTT
# PYTTT
# PYTTTT


# ============================================================

# Question-19: Does the Loop Run at All
x = 3

while x > 10:
    print("Inside")
    x += 1

print(x)

# Output:
# 3


# ============================================================

# Question-20: Find the Problem

# i = 1
#
# while i <= 4:
#     print(i, end=" ")
#     i -= 1
#
# print("Finished")

