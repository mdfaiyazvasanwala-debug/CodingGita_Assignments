# Level 3 — Mixed Logic and Repeated Sequences


# Question-24


# row = int(input("Enter Rows:-"))


# for i in range(1,row+1):
#     for j in range(i):
#         print("*" , end="")
#     print()

# for i in range(row-1,0,-1):
#     for j in range(i):
#         print("*" , end="")
#     print()

    
# Question-25


# row = int(input("Enter Rows:-"))

# for i in range(row , 0 ,-1):
#     for j in range(1,i+1):
#         print(j , end="")
#     print()

# for i in range(2, row+1):
#     for j in range( 1 ,i+1):
#         print( j , end="")
#     print()


# Question-26


# row = int(input("Enter Rows:-"))

# for i in range( row , 0 , -1):
#     for j in range(1 ,i+1):
#         print(chr (64+j) , end="")
#     print()

# for i in range(2 , row+1):
#     for j in range(1,i+1):
#         print(chr(64+j) , end="")
#     print()



# Question-27


# row = int(input("Enter Rows:-"))

# for i in range( 1 ,row+1):
#     for j in range(row-i ,0-i ,-1):
#         if j%2==0:
#             print("*" , end="")
#         else:
#             print("#" , end="")
#     print()


# Question-28


# row = int(input("Enter Rows:-"))

# for i in range(1 ,row+1):
#     for j in range(row-i , 0 -i ,-1):
#         if j%2==0:
#             print("1" , end="")
#         else:
#             print("0" , end="")
#     print()


# Question-29


# row = int(input("Enter Rows:-"))

# for i in range(1 , row+1):
#     for j in range(1,row+1):
#         print(i*j , end=" ")
#     print()


# Question-30


# row = int(input("Enter Rows:-"))


# for i in range(1 , row+1):
#     if i%2==0:
#         for k in range(i , 0 ,-1):
#             print( k , end="")
#     else:
#         for l in range(1,i+1):
#             print(l , end="")
#     print()


# Question-31


# row = int(input("Enter Rows:-"))

# for i in range(1 , row+1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i+1):
#         print(k , end="")
#     for l in range(i-1,0,-1):
#         print(l , end="")
#     print()

# for i in range(row-1 , 0 ,-1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i+1):
#         print( k , end="")
#     for l in range(i-1,0,-1):
#         print(l , end="")
#     print()


# Question-32

# n = int(input("Enter number: "))

# for i in range(2 * n - 1):
#     for j in range(2 * n - 1):
#         top = i
#         left = j
#         bottom = 2 * n - 2 - i
#         right = 2 * n - 2 - j

#         print(n - min(top, left, bottom, right), end=" ")
#     print()






