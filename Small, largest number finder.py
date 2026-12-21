import sys

print("This is a program to find the largest, second largest and the smallest number in your list")
number_list = input("Enter the numbers: ").split()
print("""Choose which number you want to see:
a. Largest, Second largest number
b. Smallest number""")
choice = input("Choose the option you want: ")
largest = float('-inf')
sec_largest = float('-inf')
smallest = float('inf')

try:
    if choice.isdigit():
        raise ValueError
except ValueError:
    print("Please enter a valid input!")
    sys.exit(1)

try:
    if not number_list:
        raise ValueError
    list_value = [int(x) for x in number_list]
except ValueError:
    print("Enter a valid input separated by integers!")
    sys.exit(1)

if choice.lower() == 'a':
    for num in number_list:
        num = int(num)
        if num > largest:
            largest = num
        elif num > sec_largest and num != largest:
            sec_largest = num
    print(f"""The largest number in the list is: {largest}
    The second largest number in the list is: {sec_largest}""")

elif choice.lower() == 'b':
    for num1 in number_list:
        num1 = int(num1)
        if num1 < smallest:
            smallest = num1
    print(f"The smallest number in the list: {smallest}")

else:
    print("Please choose a valid option!")


