import random

guess_number = random.randint(1, 100)
attempts= 0

print("Welcome to Number guessing game..")
while True:
    guess = int(input("Guess the right number: "))
    attempts+= 1

    if guess < guess_number:
        print("Too Low!, Try again")
    elif guess > guess_number:
        print("Too High!, Try again")
    else:
        print(f"Congrats! You found the number {guess_number}")
        print(f"Total attempts: {attempts}")
        break