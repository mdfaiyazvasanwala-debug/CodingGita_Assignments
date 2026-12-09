# Section B — Statement-Based Programming Questions

# Question-19

# def greet_student():
#     student_name = "Thor"
#     print (f"Welcome to Python, {student_name}")
# greet_student()
# greet_student()

# Question-20

# def add(a,b):
#     print(a+b)

# def sub(a,b):
#     print(a-b)

# def multi(a,b):
#     print(a*b)

# def div(a,b):
#     print(a/b)

# add(7,8)
# sub(7,8)
# multi(7,8)
# div(7,8)


# Question-21

# def display_result(name , marks):
#     student_name = name
#     student_marks = marks
#     percentage =  (marks /100)*100
#     print("Student Name:-" , student_name)
#     print("Student Marks:-" , student_marks)
#     print("Student Percentage:-" , percentage , "%")
#     print("="*25)

# display_result("Thor" , 95)
# display_result("Dr Doom" , 98)
# display_result("Hulk" , 94)


# Question-22

# visitor_count = 0
# def record_visit():
#     global visitor_count
#     visitor_count+=1
#     print(visitor_count)

# record_visit()
# record_visit()
# record_visit()
# record_visit()
# record_visit()
# print("Total Number of Visitors =>" , visitor_count)


# Question-23

# total_amount = 0
# def add_item(price):
#     global total_amount
#     total_amount+=price
#     print("Updated Price =>" , total_amount)


# add_item(1000)
# add_item(1500)
# add_item(200)
# add_item(700)
# print("Total Amount =>" , total_amount)


# Question-24

# def celsius_to_fahrenheit(celsius):
#     fahrenheit = (celsius * 9/5) + 32
#     print(f"{celsius}°C = {fahrenheit}°F")

# def fahrenheit_to_celsius(fahrenheit):
#     celsius = (fahrenheit - 32) * 5/9
#     print(f"{fahrenheit}°F = {celsius:.2f}°C")

# # Calling celsius_to_fahrenheit() multiple times
# celsius_to_fahrenheit(0)
# celsius_to_fahrenheit(25)
# celsius_to_fahrenheit(100)

# # Calling fahrenheit_to_celsius() multiple times
# fahrenheit_to_celsius(32)
# fahrenheit_to_celsius(77)
# fahrenheit_to_celsius(212)


# Question-25

# def find_largest(num1, num2 , num3):
#     if (num1 > num2 and num1 > num3):
#         largest = num1
#     elif(num2>num1 and num2 >num3):
#         largest = num2
#     else:
#         largest=num3

#     print("the Largest Number Is =>" , largest)
#     print("="*30)


# find_largest(10, 25, 15)
# find_largest(50, 20, 75)
# find_largest(8, 8, 3)


# Question-26

# def calculate_salary(salary):
#     print("----------- Salary Summary -------------")
#     HRA = salary * 0.2
#     travel = salary * 0.1
#     total_salary = salary + HRA + travel
#     print("Basic Salary     :", salary)
#     print("HRA(20%)         :",HRA)
#     print("Travel Allowance :",travel)
#     print("Gross Salary     :" , total_salary)
#     print("-"*40)

# calculate_salary(25000)
# calculate_salary(40000)
# calculate_salary(55000)

# Question-27

# attempt_count = 0 
# def record_attempt():
#     global attempt_count
#     attempt_count +=1
#     print("Current Exam Attempt :",attempt_count)
# record_attempt()
# record_attempt()
# record_attempt()
# record_attempt()
# print( "Total Number of Attempt :" , attempt_count)


# Question-28

# def login_system():
#     correct_username = "admin"
#     correct_password = "12345"

#     def check_credentials(username, password):
#         if username == correct_username and password == correct_password:
#             print("Login successful")
#         else:
#             print("Invalid username or password")

#     check_credentials("admin", "12345")
#     check_credentials("user", "12345")
#     check_credentials("admin", "9999")

# login_system()

# # Question-29

# def bank_account():
#     balance = 5000

#     def show_balance():
#         print("Current Balance:", balance)

#     print("Initial Balance:")
#     show_balance()

#     balance += 2000

#     print("After Deposit:")
#     show_balance()

# bank_account()

# # Question-30

# def bank_account():
#     balance = 5000

#     def deposit(amount):
#         nonlocal balance
#         balance += amount
#         print(f"Deposited ₹{amount}")
#         print("Balance:", balance)

#     def withdraw(amount):
#         nonlocal balance
#         if amount <= balance:
#             balance -= amount
#             print(f"Withdrawn ₹{amount}")
#             print("Balance:", balance)
#         else:
#             print("Insufficient funds!")

#     deposit(1000)
#     withdraw(1500)
#     deposit(2000)
#     withdraw(3000)

# bank_account()

# # Question-31

# def analyze_student(name, mark1, mark2, mark3):
#     total = 0
#     average = 0

#     def calculate_total():
#         nonlocal total
#         total = mark1 + mark2 + mark3
#         print("Total Marks:", total)

#     def calculate_average():
#         nonlocal average
#         average = total / 3
#         print("Average Marks:", average)

#     def display_report():
#         print("\nStudent Report")
#         print("Name:", name)
#         print("Total:", total)
#         print("Average:", average)

#     calculate_total()
#     calculate_average()
#     display_report()

# analyze_student("Rahul", 85, 90, 88)
# analyze_student("Priya", 78, 82, 91)

# Question-32

# def digital_wallet():
#     wallet_balance = 1000

#     def add_money(amount):
#         nonlocal wallet_balance
#         wallet_balance += amount
#         print(f"Added ₹{amount}")
#         show_balance()

#     def spend_money(amount):
#         nonlocal wallet_balance
#         if amount <= wallet_balance:
#             wallet_balance -= amount
#             print(f"Spent ₹{amount}")
#         else:
#             print("Insufficient balance")
#         show_balance()

#     def show_balance():
#         print("Wallet Balance:", wallet_balance)

#     show_balance()
#     add_money(500)
#     spend_money(300)
#     add_money(1000)
#     spend_money(700)

# digital_wallet()

# Question-33

# def electricity_bill(name, units):

#     charge = 0
#     surcharge = 0

#     def calculate_charge():
#         nonlocal charge

#         if units <= 100:
#             charge = units * 2
#         elif units <= 200:
#             charge = (100 * 2) + ((units - 100) * 3)
#         else:
#             charge = (100 * 2) + (100 * 3) + ((units - 200) * 5)

#     def calculate_surcharge():
#         nonlocal surcharge
#         surcharge = charge * 0.05

#     def display_bill():
#         final_bill = charge + surcharge

#         print("\n----- Electricity Bill -----")
#         print("Customer:", name)
#         print("Units Consumed:", units)
#         print("Electricity Charge: ₹", charge)
#         print("Surcharge (5%): ₹", surcharge)
#         print("Final Bill: ₹", final_bill)

#     calculate_charge()
#     calculate_surcharge()
#     display_bill()


# electricity_bill("Amit", 80)
# electricity_bill("Neha", 150)
# electricity_bill("Raj", 250)

# Question-34

# def place_order(customer_name, p1, p2, p3):

#     subtotal = 0
#     discount = 0

#     def calculate_subtotal():
#         nonlocal subtotal
#         subtotal = p1 + p2 + p3

#     def apply_discount():
#         nonlocal discount
#         if subtotal >= 1000:
#             discount = subtotal * 0.10
#         else:
#             discount = 0

#     def print_invoice():
#         final_amount = subtotal - discount

#         print("\n----- Invoice -----")
#         print("Customer:", customer_name)
#         print("Subtotal: ₹", subtotal)
#         print("Discount: ₹", discount)
#         print("Final Amount: ₹", final_amount)

#     calculate_subtotal()
#     apply_discount()
#     print_invoice()


# place_order("Rahul", 300, 400, 500)
# place_order("Priya", 200, 250, 300)
# place_order("Karan", 700, 600, 200)

# Question-35

# def attendance_tracker(student_name, total_classes, attended_classes):

#     def mark_attendance():
#         nonlocal attended_classes
#         attended_classes += 1

#     def calculate_percentage():
#         return (attended_classes / total_classes) * 100

#     def display_status():
#         percentage = calculate_percentage()

#         print("\nStudent Name:", student_name)
#         print("Attended Classes:", attended_classes)
#         print("Total Classes:", total_classes)
#         print("Attendance Percentage: {:.2f}%".format(percentage))

#         if percentage >= 75:
#             print("Status: Eligible")
#         else:
#             print("Status: Not Eligible")

#     display_status()

#     mark_attendance()
#     mark_attendance()

#     print("\nAfter Marking Attendance Twice:")
#     display_status()


# attendance_tracker("Aman", 50, 35)
# attendance_tracker("Sneha", 40, 30)

