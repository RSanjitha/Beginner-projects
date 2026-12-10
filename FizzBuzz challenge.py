num = 1
print("Welcome to the FizzBuzz Game!")
start_stat= input("Lets get started? (Yes/No)").lower()
if start_stat == "yes":
    while num <= 100:
        if num % 3 == 0 and num % 5 == 0:
            print("FizzBuzz")
        elif num % 3 == 0:
            print("Fizz")
        elif num % 5 == 0:
            print("Buzz")
        else:
            print(num)
        num += 1
elif start_stat == "no":
    print("Type yes to start")
else:
    print("Game completed")


