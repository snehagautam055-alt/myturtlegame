import random
secret_number = random.randint(1, 100)
guess = 0
tries = 0
print(f"GUESS A NUMBER FROM 1-100 IN {7 - tries} TRIES")
while guess != secret_number and tries < 7:
    guess = int(input("Enter your guess: "))
    tries += 1
    if guess > secret_number:
        print("TOO HIGH!")
    if guess < secret_number:
        print("TOO LOW!")
if guess == secret_number:
    print("YOU ARE RIGHT! GENIUS")
else:
    print(f"WRONG! the number was:{secret_number}")
input("press ENTER to close")