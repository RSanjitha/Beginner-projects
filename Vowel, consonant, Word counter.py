import sys

print("Welcome to the Vowel, Consonant and Word counter program!")
print("We have 2 options for you today:")
print("1. Vowel and Consonant counter")
print("2. Word counter")
option_tracker = input("Which option would you like to take today: ")

try:
    option_tracker = float(option_tracker)
except ValueError:
    print("You did not enter a valid option. Try again!")
    sys.exit(1)

if option_tracker == 1.0:
    word_checker = str(input("Enter the word you want to check: "))
    word_checker1 = word_checker.lower()
    vowel_count = 0
    consonant_count = 0

    try:
        if word_checker1.isdigit():
            raise ValueError
    except ValueError:
        print("Enter a valid word!")
        sys.exit(1)


    for char in word_checker1:
        if char in ['a','e','i','o','u']:
            vowel_count = vowel_count + 1
        else:
            consonant_count = consonant_count + 1
    print(f"The number of vowels in {word_checker} is {vowel_count}")
    print(f"The number of consonants in {word_checker} is {consonant_count}")

elif option_tracker == 2.0:
    word_counter = input("Enter the sentence you want to count: ")
    no_of_words = 0
    word_counter1 = word_counter.split(" ")

    for word in word_counter1:
        no_of_words = no_of_words + 1
    print(f"The number of words in ({word_counter}) is {no_of_words}")

else:
    print("You did not enter a valid option. Try again!")





