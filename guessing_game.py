# guessing_game.py
import random

print("Welcome to the Guessing Game!")
print("I am thinking of a number between 1 and 100.")
print("You have 10 attempts to guess it correctly.")

# Step 1: Generate a random number
secret_number = random.randint(1, 100)

# Step 2: Track the number of attempts
attempts = 0
max_attempts = 10

# Step 3: Game loop
while True:
    try:
        # Get user's guess
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("❌ Please enter a valid number!")
        continue  # Skip this loop and ask again

    # Count the attempt
    attempts += 1

    # Step 4: Check if maximum attempts reached
    if attempts > max_attempts:
        print(f"😞 You've reached the maximum of {max_attempts} attempts!")
        print(f"The correct number was {secret_number}. Better luck next time!")
        break

    # Step 5: Compare guess with secret number
    if guess < secret_number:
        print("📉 Too low! Try again.")
    elif guess > secret_number:
        print("📈 Too high! Try again.")
    else:
        print(f"🎉 Correct! You guessed the number in {attempts} tries!")
        break
