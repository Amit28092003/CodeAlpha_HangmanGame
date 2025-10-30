import random
import sys

# List of predefined words
WORD_LIST = ["python", "hangman", "university", "computer", "network"]

# Hangman stages (6 wrong guesses allowed)
HANGMAN_STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ======="""
]


def choose_word(word_list):
    """Select a random word from the list."""
    return random.choice(word_list)


def display_progress(secret_word, correct_guesses):
    """Show letters guessed and underscores for others."""
    return " ".join([ch if ch in correct_guesses else "_" for ch in secret_word])


def get_player_guess(already_guessed):
    """Ask player for a letter guess."""
    while True:
        guess = input("Enter your guess (a single letter): ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one letter.")
            continue
        if guess in already_guessed:
            print(f"You already guessed '{guess}'. Try another.")
            continue
        return guess


def play_game():
    secret = choose_word(WORD_LIST)
    correct_guesses = set()
    wrong_guesses = set()
    max_wrong = 6

    print("\nWelcome to Hangman!")

    while True:
        print(HANGMAN_STAGES[len(wrong_guesses)])
        print("Word:", display_progress(secret, correct_guesses))
        print(f"Wrong guesses ({len(wrong_guesses)}/{max_wrong}): {' '.join(sorted(wrong_guesses))}")

        if all(ch in correct_guesses for ch in secret):
            print("\n🎉 You guessed the word:", secret)
            break

        if len(wrong_guesses) >= max_wrong:
            print("\n❌ You've run out of guesses!")
            print(HANGMAN_STAGES[-1])
            print("The correct word was:", secret)
            break

        guess = get_player_guess(correct_guesses | wrong_guesses)

        if guess in secret:
            print(f"✅ Good job! '{guess}' is in the word.")
            correct_guesses.add(guess)
        else:
            print(f"❌ Sorry, '{guess}' is NOT in the word.")
            wrong_guesses.add(guess)

        print("-" * 40)

    while True:
        again = input("Play again? (y/n): ").strip().lower()
        if again in ("y", "yes"):
            return True
        if again in ("n", "no"):
            return False
        print("Please enter y or n.")


def main():
    """Main loop."""
    try:
        while True:
            if not play_game():
                print("\nThanks for playing Hangman!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nGame interrupted. Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
