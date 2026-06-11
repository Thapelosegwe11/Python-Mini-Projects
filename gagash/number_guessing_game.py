print("==" * 30)
print("\t ***WELCOME TO THE GUESSING GAME*** ")
print("==" * 30)
print("Select a number from 1-20 to see if it matches the secret number")
print("==" * 30)

attempts = 0
secrete_number = 11
guess = int(input("Enter your number: "))
attempts += 1

while guess != secrete_number:
    if guess < secrete_number:
        print("Too low, try again")
    else:
        print("Too high, try again")
    guess = int(input("Enter your number: "))
    attempts += 1

print(f"Congratulations! The secret number was {secrete_number}")
print(f"It took you {attempts} attempt(s)")