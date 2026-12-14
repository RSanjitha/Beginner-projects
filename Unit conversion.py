import sys

def cel_to_far (celsius):
    fahrenheit = (celsius * (9/5)) + 32
    return fahrenheit

def far_to_cel (fahrenheit):
    celsius = (fahrenheit - 32) * (5/9)
    return celsius

def km_to_miles (Kilometer):
    Miles = Kilometer * 0.621371
    return Miles

def miles_to_km (Miles):
    Kilometer = Miles / 0.621371
    return Kilometer

def kg_to_pound (kilogram):
    Pounds = kilogram * 2.20462
    return Pounds

def pound_to_kg (Pounds):
    kilogram = Pounds / 2.20462
    return kilogram

print("Welcome to the unit converter! Choose the metric that you want to calculate:")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
print("3. Kilometer to Miles")
print("4. Miles to Kilometer")
print("5. Kilogram to Pounds")
print("6. Pounds to Kilogram")
option = input("Enter the option you want:")

try:
    option = float(option)
except ValueError:
    print("Enter a valid number!")
    sys.exit(1)
    

if option == 1.0:
    celsius = float(input("Enter the temperature in celsius: "))
    print(f"The temperature in Fahrenheit is: ", cel_to_far(celsius))

elif option == 2.0:
    fahrenheit = float(input("Enter the temperature in Fahrenheit: "))
    print(f"The temperature in Celsius is: ", far_to_cel(fahrenheit))

elif option == 3.0:
    Kilometer = float(input("Enter the distance in Kilometer: "))
    print(f"The distance in miles is: ", km_to_miles(Kilometer))

elif option == 4.0:
    Miles = float(input("Enter the distance in Miles: "))
    print(f"The distance in Kilometer is: ", miles_to_km(Miles))

elif option == 5.0:
    kilogram = float(input("Enter the weight in kilogram: "))
    print(f"The weight in pounds is: ", kg_to_pound(kilogram))

elif option == 6.0:
    Pounds = float(input("Enter the weight in pounds: "))
    print(f"The weight in Kilogram is: ", pound_to_kg(Pounds))

else:
    print("You did not enter a valid option!")
