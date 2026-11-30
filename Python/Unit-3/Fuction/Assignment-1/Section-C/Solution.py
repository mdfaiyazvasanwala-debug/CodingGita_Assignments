# Section C — Default and Keyword Arguments

# Question-11

# def greet_user(name, message="Welcome to Python!"):
#     print("======================")
#     return name , message

# name , message = greet_user("Rahul", "Good Morning!")
# print(f"Hello {name}!")
# print(f"{message}!")

# name , message = greet_user("Priya")
# print(f"Hello {name}!")
# print(f"{message}!")

# name , message = greet_user("Aman", message="Keep Learning!")
# print(f"Hello {name}!")
# print(f"{message}!")



# Question-12

# def calculate_electricity_bill(units, rate=7):
#     bill = units * rate
#     return bill


# bill_1 = calculate_electricity_bill(100)
# print("Bill 1:" , bill_1)

# bill_2 = calculate_electricity_bill(100, 8)
# print("Bill 2:" , bill_2)

# bill_3 = calculate_electricity_bill(rate=6, units=100)
# print("Bill 3:" , bill_3)


# Question-13

# def calculate_salary(basic_salary, bonus=2000, deduction=500):
#     final_salary = basic_salary + bonus - deduction
#     return final_salary

# final_salary = calculate_salary(25000)
# print("Salary =>" , final_salary)

# final_salary = calculate_salary(25000, 3000)
# print("Salary =>" , final_salary)

# final_salary = calculate_salary(25000, 3000, 1000)
# print("Salary =>" , final_salary)

# final_salary = calculate_salary(basic_salary=25000, deduction=800, bonus=4000)
# print("Salary =>" , final_salary)


# Question-14


# def count_digits(number):
#     count = 0
#     if number ==0:
#         return 1
#     if number < 0:
#         number = -(number)
    
#     while number>0:
#         count+=1
#         number//=10
#     return count

# count = count_digits(0)
# print("Total digits:", count)
# count = count_digits(4826)
# print("Total digits:", count)
# count = count_digits(90000)
# print("Total digits:", count)
# count = count_digits(7)
# print("Total digits:", count)


# Question-15

# def sum_of_digits(number):
#     sum = 0
#     if number==0:
#         return 0
#     if number <0 :
#         number = -(number)
#     while number > 0:
#         result = number%10
#         sum += result
#         number//=10
#     return sum

# sum = sum_of_digits(123)
# print("Sum of digits :" , sum )

# sum = sum_of_digits(482)
# print("Sum of digits :" , sum )

# sum = sum_of_digits(9005)
# print("Sum of digits :" , sum )

# sum = sum_of_digits(7)
# print("Sum of digits :" , sum )


# Question-16

# def reverse_number(number):
#     reverse_num = 0
#     while number >0:
#         sum = number%10;
#         reverse_num = (reverse_num)*10 + sum 
#         number //=10
#     return reverse_num

# result = reverse_number(123)
# print("Reversed number:", result)


# Question-17

# def is_palindrome(number):
#     reversed_num = 0
#     original = number
#     while number>0:
#         digits = number%10
#         reversed_num = (reversed_num)*10 + digits
#         number//=10
#     return reversed_num , original

# result , original = is_palindrome(121)
# if (result == original):
#     print("True")
# else:
#     print("False")

# result , original = is_palindrome(1331)
# if (result == original):
#     print("True")
# else:
#     print("False")

# result , original = is_palindrome(123)
# if (result == original):
#     print("True")
# else:
#     print("False")

# result , original = is_palindrome(7)
# if (result == original):
#     print("True")
# else:
#     print("False")


# Question-18

# def is_prime(number):
#     count = 0
#     for i in range(1,number+1):
#         if(number%i == 0):
#             count+=1
#     return count

# result = is_prime(2)
# if (result ==2):
#     print("Prime Number")
# else:
#     print("Not a Prime Number")

# result = is_prime(17)
# if (result ==2):
#     print("Prime Number")
# else:
#     print("Not a Prime Number")

# result = is_prime(21)
# if (result ==2):
#     print("Prime Number")
# else:
#     print("Not a Prime Number")

# result = is_prime(1)
# if (result ==2):
#     print("Prime Number")
# else:
#     print("Not a Prime Number")

# result = is_prime(0)
# if (result ==2):
#     print("Prime Number")
# else:
#     print("Not a Prime Number")


# Question-19


# def display_primes(start, end):
#     count=0

#     print("Prime number:" , end=" ")
#     for i in range(start , end +1):
#         if i <=1:
#             continue
#         is_prime = True

#         for j in range(2,i):
#             if(i%j==0):
#                 is_prime = False
#                 break

#         if is_prime:
#             print(i , end=" ")
#             count+=1
#     print()
#     print("Total prime Number:" , count)
    
# display_primes(10, 30)
# display_primes(1,10)
# display_primes(20,25)
# display_primes(14,16)


# Question-20

# def display_student_report(name, mark_1, mark_2, mark_3):
#     print("==============================")
#     print("        STUDENT REPORT        ")
#     print("==============================")
#     total = mark_1 + mark_2 + mark_3
#     percentage = ((total)/300 ) * 100 
#     if percentage >=40 :
#         result = "Pass"
#     else:
#         result = "Fail"
        
#     return name , total , percentage , mark_1 , mark_2 , mark_3 ,result


# name , total , percentage , mark_1 , mark_2 , mark_3 , result= display_student_report("Rahul", 75, 80, 65)
# print("Name :" , name)
# print("Subject 1 :" , mark_1)
# print("Subject 2 :" , mark_2)
# print("Subject 3 :" , mark_3)
# print("------------------------------")
# print("Total :" ,  total , "/ 300")
# print("Percentage :" ,  round(percentage , 2) , "%")
# print ( "Result :" , result)


# name , total , percentage , mark_1 , mark_2 , mark_3 , result= display_student_report("Priya", 35,45,40)
# print("Name :" , name)
# print("Subject 1 :" , mark_1)
# print("Subject 2 :" , mark_2)
# print("Subject 3 :" , mark_3)
# print("------------------------------")
# print("Total :" ,  total , "/ 300")
# print("Percentage :" ,  round(percentage , 2) , "%")
# print ( "Result :" , result)


# name , total , percentage , mark_1 , mark_2 , mark_3 , result= display_student_report("Aman", 20,30,25)
# print("Name :" , name)
# print("Subject 1 :" , mark_1)
# print("Subject 2 :" , mark_2)
# print("Subject 3 :" , mark_3)
# print("------------------------------")
# print("Total :" ,  total , "/ 300")
# print("Percentage :" ,  round(percentage , 2) , "%")
# print ( "Result :" , result)


# name , total , percentage , mark_1 , mark_2 , mark_3 , result= display_student_report("Neha", 100,100,100)
# print("Name :" , name)
# print("Subject 1 :" , mark_1)
# print("Subject 2 :" , mark_2)
# print("Subject 3 :" , mark_3)
# print("------------------------------")
# print("Total :" ,  total , "/ 300")
# print("Percentage :" ,  round(percentage , 2) , "%")
# print ( "Result :" , result)

















