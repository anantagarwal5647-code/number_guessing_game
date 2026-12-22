"""Number Guessing Game."""
import random


def play():
    secret = random.randint(1, 100)
    attempts = 0
    print("I picked a number from 1 to 100.")

    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please type a whole number.")
            continue

        if not 1 <= guess <= 100:
            print("Stay between 1 and 100.")
            continue

        attempts += 1
        if guess < secret:
            print("Higher!")
        elif guess > secret:
            print("Lower!")
        else:
            print(f"Correct! You took {attempts} attempts.")
            break


def main():
    while True:
        play()
        if input("Play again? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()
