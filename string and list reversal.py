import sys

print("Welcome to the reversal machine! Here we will be reversing a list or a string in 3 ways.")
option = input(""" Select one of the following options:
1. Reverse a string
2. Reverse a list """)

try:
    option = int(option)
except ValueError:
    print("Please enter a valid option!")
    sys.exit(1)

if option == 1:
    print(""" There are three ways to reverse a string:
    a. slicing
    b. looping
    c. reverse function""")
    choice = input("Enter the method you want us to use: ")
    sentence = str(input("Enter the word or sentence you want us to reverse: "))

    try:
        if choice.isdigit():
            raise ValueError
    except ValueError:
        print("Enter a valid input!")
        sys.exit(1)

    if choice.lower() == 'a':
        reversed_sentence = sentence[::-1]
    elif choice.lower() == 'b':
        reversed_sentence = ''
        for word in sentence:
            reversed_sentence = word + reversed_sentence
    elif choice.lower() == 'c':
        reversed_sentence = "".join(reversed(sentence))
    else:
        print("Enter a valid option!")
    print(f"The reversed sentence is: {reversed_sentence}")

elif option == 2:
    print("""There are three ways to reverse a list:
    a. slicing
    b. looping
    c. reverse function """)
    choice1 = input("Enter the method you want us to use: ")
    list1 = []
    list1 = input("Enter the list you want us to reverse: ").split()

    if choice1.lower() == 'a':
        reversed_list = list1[::-1]
    elif choice1.lower() == 'b':
        reversed_list = []
        for word in list1:
            reversed_list.insert(0, word)
    elif choice1.lower() == 'c':
        reversed_list = list(reversed(list1))
    else:
        print("Enter a valid option!")
    print(f"The reversed list is: {reversed_list}")

else:
    print("Enter a valid option!")
    


