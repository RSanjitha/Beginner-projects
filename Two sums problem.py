import sys

print("This is a program for Two sums, where you give a number and a target value and we find you the partner number!")
list_of_numbers = input("Enter the values for the list: ").split()
dict_list = {}
target_num = int(input("Enter the target number: "))

try:
    if not list_of_numbers:
        raise ValueError
    list_values = [int(x) for x in list_of_numbers]
except ValueError:
    print("Please enter valid values!")
    sys.exit(1)

for position, number in enumerate(list_values):
    dict_list[number] = position

found_hash = False
for position, number in enumerate(list_values):
    needed_num = target_num - number
    if needed_num in dict_list:
        print(f"The {number} in position {position} can be added with {needed_num} in position {dict_list[needed_num]} to get {target_num}")
        found_hash = True
    dict_list[number] = position

if not found_hash:
    print("No partner number found!")

found = False
for i in range(len(list_values)):
    for j in range(i+1, len(list_values)):
        if list_values[i] + list_values[j] == target_num:
            print(f"The {list_values[i]} in position {i} can be added with {list_values[j]} in position {j} to get the {target_num}")
            found = True
        
if not found:
    print(f"The value that pairs to get {target_num} does not exist")




