import random


def play():
    print("=== Number Guessing Game ===")
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess it?\n")

    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        try:
            guess = int(input(f"Guess ({remaining} attempt{'s' if remaining != 1 else ''} left): "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.\n")
            continue

        # TODO: track and display the high score (fewest attempts to win) across games
        attempts += 1

        if guess == secret:
            print(f"\nCorrect! You got it in {attempts} attempt{'s' if attempts != 1 else ''}!")
            return
        elif guess < secret:
            print("Too low!\n")
        else:
            print("Too high!\n")

    print(f"\nOut of attempts! The number was {secret}.")


def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()
