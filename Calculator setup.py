import math
num_1 = input("Enter your first number:")
num_1 = float(num_1)
operation = input("What operation do you want to do? (+, -, *, /)")
num_2 = input("Enter your last number:")
num_2 = float(num_2)
total = 0
if operation == "+":
    total = num_1 + num_2
elif operation == "-":
    total = num_1 - num_2
elif operation == "*":
    total = num_1 * num_2
elif operation == "/" and num_2 != 0:
    total = num_1 / num_2
else:
    print("Invalid input. Try again")
print("Total value: ", total)



