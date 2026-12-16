import shopping_utils

price = float(input("Enter product price:"))
qty = int(input("Enter quantity:"))

subtotal = shopping_utils.calculate_subtotal(price , qty)
discount = shopping_utils.calculate_discount(subtotal)
final_amt = shopping_utils.calculate_final_amount(subtotal,discount)
shopping_utils.display_bill(subtotal,discount , final_amt)

