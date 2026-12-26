
# ============================================
# PROJECT 02: NUMBER GUESSING GAME & WORD COUNTER
# ============================================

# STEP 1: Import required modules
import random
import string
from collections import Counter


# STEP 2: Number Guessing Game
def guessing_game():

    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100.")
    print("You have 10 attempts.")

    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == number:
                score = 100 - (attempts - 1) * 10

                print("\nCongratulations! You guessed correctly.")
                print("Attempts used:", attempts)
                print("Your score:", score)
                return

            elif guess < number:
                print("Too low! Try again.")

            else:
                print("Too high! Try again.")

            print("Attempts remaining:", max_attempts - attempts)

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    print("\nGame Over!")
    print("The correct number was:", number)
    print("Your score: 0")


# STEP 3: Word Counter
def word_counter():

    filename = input("\nEnter text file name: ").strip()

    if filename == "":
        filename = "sample.txt"

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

        # Remove punctuation
        text = text.translate(
            str.maketrans("", "", string.punctuation)
        )

        # Split text into words
        words = text.split()

        if len(words) == 0:
            print("\nThe file is empty!")
            return

        # Count word frequency
        word_frequency = Counter(words)

        print("\n===== WORD FREQUENCY REPORT =====")
        print("Total words:", len(words))
        print("Unique words:", len(word_frequency))

        print("\nMost Common Words:")

        for word, count in word_frequency.most_common(10):
            print(word, ":", count)

    except FileNotFoundError:
        print("Error! File not found.")

    except OSError:
        print("Error! Unable to read the file.")


# STEP 4: Main Menu
def main():

    while True:

        print("\n====================================")
        print(" NUMBER GUESSING GAME & WORD COUNTER")
        print("====================================")

        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                guessing_game()

            elif choice == 2:
                word_counter()

            elif choice == 3:
                print("\nThank you for using the application!")
                print("Program closed successfully.")
                break

            else:
                print("Invalid choice! Please select 1, 2 or 3.")

        except ValueError:
            print("Invalid input! Enter a menu number.")


# STEP 5: Start the Program
if __name__ == "__main__":
    main()
