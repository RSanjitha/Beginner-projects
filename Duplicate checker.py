import sys

print("This is a program to convert your input into a list, set and dictionary and delete the duplicates within!")
number_list = input("Enter the list of elements that you want to compare: ").split()
unique_list = []
number_list1 = number_list
unique_set = []
seen = set()

try:
    if not number_list:
        raise ValueError
except:
    print("Please enter values for us to check!")
    sys.exit(1)

for num in number_list:
    if num not in unique_list:
        unique_list.append(num)
print(f"The list after removing duplicates: {unique_list}")

for num in number_list1:
    if num not in seen:
        seen.add(num)
        unique_set.append(num)
print(f"The set after removing duplicates: {unique_set}")

unique_dict = list(dict.fromkeys(number_list))
print(f"The dict after removing duplicates: {unique_dict}")

