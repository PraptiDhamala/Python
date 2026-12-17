import random


def play_guessing_game():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("I'm thinking of a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(
                    f"Correct! You guessed {secret_number} in {attempts}"
                    " attempts."
                )
                break
        except ValueError:
            print("Please enter a valid whole number.")


if __name__ == "__main__":
    play_guessing_game()