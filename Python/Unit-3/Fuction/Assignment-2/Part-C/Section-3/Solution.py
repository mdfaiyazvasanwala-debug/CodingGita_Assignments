# Section 3 — Keyword Arguments and Combining Arguments

# Question-37

# def display_profile(name, age, city, course):
#     print("----------STUDENT PROFILE----------")
#     print("Name   :" , name)
#     print("Age    :" , age)
#     print("City   :" , city)
#     print("Course :" , course)
#     print("-----------------------------------")

# display_profile("Riya", 18 , "Ahmedabad" , "B.Tech")
# display_profile("Aman", 20 , "Surat" , "BCA")
# display_profile("Neha", 19 , "Vadodara" , "B.Sc")


# Question-38


# def recharge_details(customer_name, amount, validity=28, data_per_day=1.5):
#     print("Name       :" , customer_name )
#     print("Amount     :" , amount)
#     print("Validity   :" , validity)
#     print("Data/Day   :" , data_per_day)
#     print("============================")

# recharge_details("Rohan", 299)
# recharge_details("Priya", 399 , 56)
# recharge_details("Aman", 199 , 28 , 2)
# recharge_details("Neha", 599 , 84 , 3)


# Question-39

# def create_order(item_name, quantity, price_per_item=100, delivery_charge=40):
#     cost = quantity * price_per_item
#     final = cost + delivery_charge
#     print("=================================")
#     return cost , final ,item_name

# c , f , i = create_order("Pen" ,5 )
# print("Item :" , i)
# print("Total Cost :" , c)
# print("Final Cost(After charges) :" , f)

# c , f , i = create_order("Book" ,2 , 150 )
# print("Item :" , i)
# print("Total Cost :" , c)
# print("Final Cost(After charges) :" , f)

# c , f , i = create_order("Bag" ,1 , 800 , 60)
# print("Item :" , i)
# print("Total Cost :" , c)
# print("Final Cost(After charges) :" , f)

# c , f , i = create_order("Bottle" ,3 , 120 , 30 )
# print("Item :" , i)
# print("Total Cost :" , c)
# print("Final Cost(After charges) :" , f)


# Question-40

# def calculate_course_fee(course_name, base_fee, discount=10, registration_charge=500):
#     discount_amt = base_fee * discount /100
#     fee_ad = base_fee - discount_amt
#     final = fee_ad + registration_charge
#     print("=============================")
#     return discount_amt , fee_ad , final , course_name

# d , fee , f , c = calculate_course_fee("Python", 10000)
# print("Course :" , c)
# print("Discount amount :" , d)
# print("Final Fees :" , f)

# d , fee , f , c = calculate_course_fee("Java", 15000 , 20)
# print("Course :" , c)
# print("Discount amount :" , d)
# print("Final Fees :" , f)

# d , fee , f , c = calculate_course_fee("Web Development", 20000 , 15 , 1000)
# print("Course :" , c)
# print("Discount amount :" , d)
# print("Final Fees :" , f)

# d , fee , f , c = calculate_course_fee("Data Science", 25000 , 25 , 1500)
# print("Course :" , c)
# print("Discount amount :" , d)
# print("Final Fees :" , f)

