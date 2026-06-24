import random

number_to_guess=random.randint(1,100)

while True:
    try:
        user=int(input("Guess the number between 1 to 100:"))

        if user<number_to_guess:
            print("LOW")
        elif user>number_to_guess:
            print("HIGH")
        else:
            print("Congratualations")
            break
    except ValueError:
        print("please enter a valid number")


