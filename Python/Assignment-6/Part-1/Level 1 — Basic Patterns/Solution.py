# Level 1 — Basic Patterns

# Question-1


# num = int(input("Enter Number:-"))

# for i in range(num):
#     for j in range(num):
#         print( "*" , end="")
#     print()


# Question-2


# row = int(input("Enter rows:-"))
# col = int(input("Enter Column:-"))

# for i in range(row):
#     for j in range(col):
#         print("*" , end="")
#     print()


# Question-3


# row = int(input("Enter rows:-"))

# for i in range(1,row+1):
#     for j in range(i):
#         print("*" , end="")
#     print()


# Question-4


# row = int(input("Enter rows:-"))

# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print( j , end="")
#     print()


# Question-5


# row = int(input("Enter rows:-"))

# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print( i , end="")
#     print()


# Question-6


# row = int(input("Enter rows:-"))

# for i in range(1,row+1):
#     for j in range(i):
#         print( chr(64+i) , end="")
#     print()


# Question-7


# row = int(input("Enter rows:-"))

# for i in range(1,row+1):
#     for j in range(1,i+1):
#         print( chr(64+j) , end="")
#     print()


# Question-8


# row = int(input("Enter rows:-"))
# num=1

# for i in range(1,row+1):
#     for j in range(i):
#         print( num , end=" ")
#         num+=1
#     print()


# Question-9


# row = int(input("Enter rows:-"))

# for i in range(1,row+1):
#     for j in range(i,0,-1):
#         if j%2==0:
#             print("0" , end=" ")
#         else :
#             print("1" , end=" ")
#     print()


# Question-10


# row = int(input("Enter rows:-"))

# for i in range(1,row+1):
#     for j in range(row+1,i,-1):
#         print("*", end="")

#     print()


# Question-11


# row = int(input("Enter rows:-"))

# for i in range(row,0,-1):
#     for j in range(1,i+1):
#         print(j, end="")

#     print()


# Question-12


# row = int(input("Enter rows:-"))

# for i in range(row,0,-1):
#     for j in range(1,i+1):
#         print(chr(64+j), end="")

#     print()


