# Level 4 — Hollow Patterns and Conditions


# Question-33

# row = int(input("Enter Rows:-"))
        
# for i in range(1,row+1):
#     for j in range(1,row+1):
#         if  i==1 or i==row or j==1 or j==row:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()


# Question-34

# row = int(input("Enter Rows:-"))
# col = int(input("Enter Column:-"))

# for i in range(1,row+1):
#     for j in range(1,col+1):
#         if i==1 or i==row or j==1 or j==col:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()


# Question-35

# row = int(input("Enter Rows:-"))

# for i in range(1,row+1):
#     for j in range(1,row+1):
#         if i ==1 or i==row or j==1 or j==row:
#             print("1" , end="")
#         else:
#             print("0" , end="")
#     print()


# Question-36

# row = int(input("Enter Rows:-"))

# for i in range(1,row+1):
#     for j in range(1,i+1):
#         if j == 1 or j==i or i==row:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()


# Question-37

# row = int(input("Enter Rows:-"))

# for i in range(row,0,-1):
#     for j in range(1,i+1):
#         if j == 1 or j==i or i==row:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()


# Question-38

# row = int(input("Enter Rows:-"))

# for i in range(1,row+1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i*2):
#         if k== 1 or i == row or k== i*2-1 :
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()


# Question-39

# row = int(input("Enter Rows:-"))

# for i in range(1,row+1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i*2):
#         if k==1 or k== 2*i-1:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()

# for i in range(row-1 , 0 , -1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i*2):
#         if k==1 or k== 2*i-1:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()


# Question-40

# row = int(input("Enter Rows:-"))

# for i in range(row , 0 ,-1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i*2):
#         if k==1 or k==2*i-1:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()

# for i in range(2,row+1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i*2):
#         if k==1 or k==2*i-1:
#             print("*" , end="")
#         else:
#             print(" " , end="") 
#     print()   



# Question-41

# row = int(input("Enter Rows:-"))

# for i in range(row, 1 ,-1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i*2):
#         if k==1 or k==2*i-1:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()

# print("*"*(row*2-1) , end="")
# print()

# for i in range(2,row+1):
#     for j in range(row-i):
#         print(" " , end="")
#     for k in range(1,i*2):
#         if k==1 or k==2*i-1:
#             print("*" , end="")
#         else:
#             print(" " , end="")
#     print()


# Question-42

row = int(input("Enter Rows:-"))


for i in range(row):
    for j in range(row):
        if j==i or j==row-1-i:
            print("*" , end="")
        else:
            print(" " ,  end="")
    print()




















