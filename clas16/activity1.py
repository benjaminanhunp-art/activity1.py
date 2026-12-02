import random

number = random.randint(1,9)
playing = True


while playing:
    guessed_number = int(input("Enter your guessed number: "))
    if guessed_number == number:
        print("You have won")

        playing = False
    else:
        print("Keep guessing")
        