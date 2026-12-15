# Question-77: Skip One Value, Then Break
i = 1

while i <= 2:
    j = 0

    while j < 5:
        j += 1

        if j == 2:
            continue

        if j == 4:
            break

        print(i, j)

    i += 1

# Output:
# 1 1
# 1 3
# 2 1
# 2 3


# ============================================================

# Question-78: Predict the Complete Output
i = 1

while i <= 3:
    j = 1

    while j <= 4:
        if j == 2:
            j += 1
            continue

        if i == 3 and j == 4:
            break

        print(i * j, end=" ")
        j += 1

    print("End")
    i += 1

print("Done")

# Output:
# 1 3 4 End
# 2 6 8 End
# 3 9 End
# Done
