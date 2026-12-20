import random

secret = random.randrange(1, 51)

total_attempts = 5
attempts = 1

print("======================")
print(" Number Guessing Game ")
print("======================")

print(f"\nIn this game, you will be given {attempts} attempts to guess a random number between 1 and 50. Let's see how many guesses it takes you.")
print("\n======================")

while attempts <= total_attempts:
    guess = int(input(f"\nThis is guess number {attempts}. What number do you think it is? "))

    if guess == secret:
        if attempts == 1:
            print(f"\nYou are correct! You guessed {secret} in {attempts} attempt.")
        else:
            print(f"\nYou are correct! You guessed {secret} in {attempts} attempts.")
        print("Well done.")
        break
    elif guess in range(secret - 5, secret + 5):
        print("\nYour answer is hot.")
    elif guess in range(secret - 10, secret - 5) or guess in range(secret + 5, secret + 10):
        print("\nYour answer is warm.")
    elif guess in range(secret - 15, secret - 10) or guess in range(secret + 10, secret + 15):
        print("\nYour answer is cool.")
    elif guess  (secret - 15) or guess >= (secret + 15):
        print("\nYour answer is cold.")

    if attempts == total_attempts:
        print(f"\nYou have reached {total_attempts} attempts. Better luck next time.")
        print(f"The number was {secret}.")
        break
    else:
        print(f"You have {total_attempts - attempts} attempts left.")
        attempts += 1
    continue

print("\n======================")
print("Thank you for playing ")
print("======================")