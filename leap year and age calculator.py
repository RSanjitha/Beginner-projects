from datetime import date
today = date.today()
import sys

print("Welcome to the calendar! We have 2 functions:")
print("1. Leap year checker")
print("2. Age calculator")
option = input("Enter the option you want to select: ")

try:
    option = float(option)
except ValueError:
    print("You entered the wrong option!")
    sys.exit(1)

if option == 1.0:
    year = input("Enter the year you want to check: ")

    try:
        if len(year) != 4:
            raise ValueError
        year = int(year)
    except ValueError:
        print("You entered the wrong input. Enter a proper year!")
        sys.exit(1)

    if ((year % 4 == 0) and (year % 100 != 0)) or year % 400 == 0:
        print(f"The year {year} is a leap year!")
    else:
        print(f"The year {year} is not a leap year!")

elif option == 2.0:
    b_day = input("Enter your birth year: ")

    try:
        if int(b_day) > date.today().year:
            print("You cannot be born in the future")
            raise ValueError
        b_day = int(b_day)
    except ValueError:
        print("This is not a valid input!")
        sys.exit(1)

    age = date.today().year - b_day
    print(f"Your age is: ", age)

else:
    print("Enter a valid option!") 

