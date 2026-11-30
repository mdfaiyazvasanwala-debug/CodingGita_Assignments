# Section B — Parameters, Arguments, and Return Values

# Question-6

# def find_largest(number_1, number_2):
#     if (number_1>number_2):
#         return  number_1 
#     else:
#         return number_2

# result = find_largest(25, 40)
# print("Largest number:", result)
# result = find_largest(90, 15)
# print("Largest number:", result)
# result = find_largest(12, 12)
# print("Largest number:" , result)
# result = find_largest(-5, -2)
# print("Largest number:" , result)

# # Question-7

# def calculate_to_fahrenheit(C):
#     return (9/5)*C + 32
# def calculate_to_celsius(F):
#     return (5/9)*(F - 32)
    


# result_1 = calculate_to_fahrenheit(0)
# result_2 = calculate_to_celsius(32)
# print("C => F" , result_1)
# print("F => C" , result_2)

# result_1 = calculate_to_fahrenheit(25)
# result_2 = calculate_to_celsius(68)
# print("C => F" , result_1)
# print("F => C" , result_2)

# result_1 = calculate_to_fahrenheit(100)
# result_2 = calculate_to_celsius(98.6)
# print("C => F" , result_1)
# print("F => C" , result_2)


# Question-8


# def calculate_sum_1(a, b):
#     print(a + b)

# def calculate_sum_2(a, b):
#     return a + b

# result_1 = calculate_sum_1(10, 20)
# result_2 = calculate_sum_2(10, 20)

# print("Result from first function:", result_1)
# print("Result from second function:", result_2)

# result_3 = calculate_sum_1(5, 7)
# result_4 = calculate_sum_2(5, 7)

# print("Result from first function:", result_3)
# print("Result from second function:", result_4)

# result_5 = calculate_sum_1(100, 250)
# result_6 = calculate_sum_2(100, 250)

# print("Result from first function:", result_5)
# print("Result from second function:", result_6)

# Answers:
# 1. calculate_sum_2() returns a value using the return statement.
# 2. The first variable contains None because calculate_sum_1()
#    only prints the result and does not return anything.
#    When a function has no return statement, Python returns None.
# 3. No. The value displayed by print() cannot be directly stored
#    as the function's return value. To store a value, the function
#    must use the return statement.


# Question-9


# def calculate_result(mark_1, mark_2, mark_3, mark_4, mark_5):
#     total = (mark_1 + mark_2 + mark_3 + mark_4 + mark_5)
#     percentage = ((mark_1 + mark_2 + mark_3 + mark_4 + mark_5) /500) * 100 
#     print("=====================================")
#     return total , percentage



# total , percentage = calculate_result(75, 80, 65, 90, 70)
# print("Total Marks =>" , total )
# print("Percentage =>" , percentage ,"%")

# total , percentage =calculate_result(50 , 60 , 55 , 65 , 70)
# print("Total Marks =>" , total )
# print("Percentage =>" , percentage ,"%")

# total , percentage =calculate_result(100 , 95 , 90 , 85 , 80)
# print("Total Marks =>" , total )
# print("Percentage =>" , percentage ,"%")


# Question-10


# def rectangle_details(length, breadth):
#     area = length * breadth
#     perimeter = 2*(length+breadth)
#     return area , perimeter
#     print("================================")

# area , perimeter = rectangle_details(10, 5)
# print("Area =>" , area)
# print("Perimeter =>" , perimeter)

# area , perimeter = rectangle_details(8, 4)
# print("Area =>" , area)
# print("Perimeter =>" , perimeter)

# area , perimeter = rectangle_details(7, 7)
# print("Area =>" , area)
# print("Perimeter =>" , perimeter)










