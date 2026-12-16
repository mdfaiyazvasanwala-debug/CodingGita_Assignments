import temprature as temp

c = float(input("Enter Temperature in Celsius :- "))
f = float(input("Enter Temperature in Fahrenheit :- "))

celsius = temp.fahrenheit_to_celsius(f)
fahrenheit = temp.celsius_to_fahrenheit(c)

print(f"{c} Celsius = {fahrenheit} Fahrenheit")
print(f"{f} Fahrenheit = {celsius} Celsius")
