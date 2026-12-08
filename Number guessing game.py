import random
num = random.randint(1, 100)

n = 0
while n < 8:
    get_value = input("Guess a number between 1 to 100 and we will see how right you are: ")
    try:
        get_value = int(get_value)
    except ValueError:
        print("Invalid attempt. Enter a number instead.")
    if num == get_value:
        print("You have guessed the correct number!")
        break
    elif num > get_value:
        print("The number is too low")
        n = n + 1
    elif num < get_value:
        print("The number is too high")
        n = n + 1
else:
    print(f"You did not guess the right number. \n Correct answer:", num)


