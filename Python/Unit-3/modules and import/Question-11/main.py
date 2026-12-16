import number_tools.basic , number_tools.advanced

i = int(input("Enter a Number:"))

even = number_tools.basic.is_even(i)
odd = number_tools.basic.is_odd(i)
square = number_tools.basic.find_square(i)

fact = number_tools.advanced.find_factorial(i)
prime = number_tools.advanced.is_prime(i)

print("\nEven:" , even)
print("Odd:" , odd)
print("Square:" , square)
print("Factorial:" , fact)
print("Prime:" , prime)

