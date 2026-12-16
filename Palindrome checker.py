print("Welcome to the Palindrome checker!")
check_string = input("Enter the string that you want to check for a palindrome: ")
check_string1 = check_string.lower()
check_string1 = check_string1.replace(" ", "")
reversed_string = ""
for char in check_string1:
    reversed_string = char + reversed_string
if reversed_string == check_string1:
    print(f"The word {check_string} is a palindrome")
else:
    print(f"The word {check_string} is not a palindrome")