# Level 5 — Advanced Shapes and Challenges


# Question-43

# row = int(input("Enter Rows:-"))

# for i in range(1,row+1):
#     for j in range(i):
#         print("*" , end="")
#     for k in range(row*2-i*2):
#         print(" " , end="")
#     for l in range(i,0,-1):
#         print("*" , end="")
#     print()

# for i in range(row-1,0,-1):
#     for j in range(i):
#         print("*" , end="")
#     for k in range(row*2-i*2):
#         print(" " , end="")
#     for l in range(i,0,-1):
#         print("*" , end="")
#     print()


# Question-44

# row = int(input("Enter Rows:-"))


# for i in range(1,row*2):
#     for j in range(1,row*2 ):
#         if i==1 or j==i or i==row*2-1 or j==row*2-i:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()


# Question-45

# row = int(input("Enter Rows:-"))

# for i in range(1,row+1):
#     for j in range(row-i):
#         print(" " ,end="")
#     for k in range(1,i+1):
#         print(chr(64+k) , end="")
#     for l in range(i-1,0,-1):
#         print(chr(64+l) , end="")
#     print()
        
# for i in range(row-1 , 0 ,-1):
#     for j in range(row-i):
#         print(" " ,end="")
#     for k in range(1,i+1):
#         print(chr(64+k) , end="")
#     for l in range(i-1,0,-1):
#         print(chr(64+l) , end="")
#     print()
        


# Question-46

# n= int(input("Enter Rows:-"))


# for i in range(n):
#     for j in range(n - i - 1):
#         print(" ", end="")

#     num = 1
#     for j in range(i + 1):
#         print(num, end=" ")
#         num = num * (i - j) // (j + 1)
#     print()


# Question-47


# n = 9

# for i in range(2):
#     for j in range(n):
#         if (i == 0 and (j >= 1 and j <= 2)) or (i == 0 and (j >= 6 and j <= 7)):
#             print("*", end="")
#         elif i == 1 and (j <= 3 or j >= 5):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# for i in range(n, 0, -2):
#     for j in range((n - i) // 2):
#         print(" ", end="")
#     for j in range(i):
#         print("*", end="")
#     print()

# Question-48:
# n = int(input("Enter size: "))

# for i in range(2 * n):
#     for j in range(4 * n):
#         x = (j - 2 * n) / n
#         y = (n - i) / n

#         if (x*x + y*y - 1)**3 - x*x*y**3 <= 0:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # Question-49:
# n = int(input("Enter odd size: "))

# for i in range(n):
#     for j in range(n):
#         if i == j or i + j == n - 1 or i == n // 2:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # Question-50:
# n = int(input("Enter size: "))
# symbol = input("Enter symbol: ")

# for i in range(n):
#     for j in range(n):
#         print(symbol, end="")
#     print()


# # Question-51:
# rows = int(input("Enter rows: "))
# columns = int(input("Enter columns: "))

# for i in range(rows):
#     for j in range(columns):
#         if i == 0 or i == rows - 1 or j == 0 or j == columns - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # Question-52:
# n = int(input("Enter size: "))
# symbol = input("Enter symbol: ")

# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(i):
#         print(symbol, end=" ")
#     print()


# # Question-53:
# n = int(input("Enter size: "))

# for i in range(n, 0, -1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()


# # Question-54:
# n = int(input("Enter size: "))

# for i in range(n):
#     for j in range(n):
#         print("*", end=" ")
#     print()


# # Question-55:
# n = int(input("Enter size: "))

# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(2 * i - 1):
#         print("*", end="")
#     print()


# # Question-56:
# n = int(input(" Enter size: "))

# for i in range(n, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     print()


# # Question-57: 
# n = int(input("Enter size: "))

# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end="")
#     print()


# # Question-58:
# n = int(input("Enter size: "))

# for i in range(n):
#     for j in range(i):
#         print(" ", end="")
#     for j in range(n - i):
#         print("*", end="")
#     print()


# # Question-59:
# n = int(input("Enter size: "))

# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(i):
#         print("*", end="")
#     print()


# # Question-60: 
# n = int(input("Enter size: "))

# for i in range(n):
#     for j in range(i):
#         print(" ", end="")
#     for j in range(i + 1, n + 1):
#         print(j, end=" ")
#     print()


# # Question-61: 
# n = int(input("Enter size: "))

# for i in range(n):
#     for j in range(i):
#         print(" ", end="")

#     width = n - i

#     for j in range(width):
#         if j == 0 or j == width - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # Question-62: 
# n = int(input("Enter size: "))

# for i in range(n):
#     for j in range(n - i - 1):
#         print(" ", end="")

#     for j in range(2 * i + 1):
#         if j == 0 or j == 2 * i:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# for i in range(n - 2, -1, -1):
#     for j in range(n - i - 1):
#         print(" ", end="")

#     for j in range(2 * i + 1):
#         if j == 0 or j == 2 * i:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # Question-63: 
# n = int(input("Enter size: "))

# for i in range(n):
#     for j in range(2 * n - 1):
#         if j == i or j == 2 * n - 2 - i:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# for i in range(n - 2, -1, -1):
#     for j in range(2 * n - 1):
#         if j == i or j == 2 * n - 2 - i:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


# # Question-64: 
# n = int(input("Enter size: "))

# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end="")
#     print()

# for i in range(n - 1, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     print()


# # Question-65: 

# for size in [3, 5, 7]:
#     print("\nTesting size:", size)

#     # Increasing triangle
#     for i in range(1, size + 1):
#         for j in range(i):
#             print("*", end="")
#         print()

#     # Reverse triangle
#     for i in range(size, 0, -1):
#         for j in range(i):
#             print("*", end="")
#         print()












