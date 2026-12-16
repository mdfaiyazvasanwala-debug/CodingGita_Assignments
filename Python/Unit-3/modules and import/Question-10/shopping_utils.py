def calculate_subtotal(price, quantity):
    subtotal = price * quantity 
    return subtotal

def calculate_discount(subtotal):
    discount = subtotal * 0.10
    return discount

def calculate_final_amount(subtotal, discount):
    final_amount = subtotal - discount
    return final_amount

def display_bill(subtotal, discount, final_amount):
    print("-------- SHOPPING BILL -------")
    print("Subtotal:" , subtotal)
    print("Discount:" , discount)
    print("Final Amount:" , final_amount)

