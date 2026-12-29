import os
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORDS_FILE = os.path.join(BASE_DIR, "words.txt")
FALLBACK_WORDS = ["python", "coding", "laptop", "matrix", "stream"]
MAX_INCORRECT = 6


def load_words(filepath=WORDS_FILE):
    if not os.path.isfile(filepath):
        print(f"Note: '{os.path.basename(filepath)}' not found. Using default fallback words.")
        return FALLBACK_WORDS.copy()

    with open(filepath, "r", encoding="utf-8") as file:
        words = [
            line.strip().lower()
            for line in file
            if line.strip() and line.strip().isalpha()
        ]

    # Duplicate words remove chesi order preserve chesthundi
    unique_words = list(dict.fromkeys(words))
    if not unique_words:
        print(f"Note: '{os.path.basename(filepath)}' has no valid words. Using default fallback words.")
        return FALLBACK_WORDS.copy()

    return unique_words


def play_round(secret_word):
    guessed_letters = []
    incorrect_guesses = 0

    print("\n=== New Round Started ===")
    print(f"Guess the word one letter at a time. You have {MAX_INCORRECT} incorrect guesses.\n")

    while incorrect_guesses < MAX_INCORRECT:
        display_word = " ".join(
            letter if letter in guessed_letters else "_" for letter in secret_word
        )
        print(f"Word: {display_word}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print(f"Remaining incorrect guesses: {MAX_INCORRECT - incorrect_guesses}")

        if "_" not in display_word:
            print(f"\nCongratulations! You guessed the word: {secret_word}\n")
            return

        guess = input("Enter a single letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter exactly one alphabetic letter.\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    print(f"Game Over! The word was: {secret_word}\n")


def main():
    words = load_words()
    print("=== Welcome to Hangman ===")
    print(f"Loaded {len(words)} words.")

    word_pool = []
    last_word = None

    while True:
        if not word_pool:
            word_pool = words.copy()
            random.shuffle(word_pool)
            # Reshuffle ayinappudu kuda previous word ventane repeat kakunda
            if last_word is not None and len(word_pool) > 1 and word_pool[-1] == last_word:
                word_pool[0], word_pool[-1] = word_pool[-1], word_pool[0]

        secret_word = word_pool.pop()
        last_word = secret_word

        play_round(secret_word)

        play_again = input("Do you want to play again? (y/n): ").strip().lower()
        if play_again not in ("y", "yes"):
            print("Thanks for playing! Bye.")
            break


if __name__ == "__main__":
    main()