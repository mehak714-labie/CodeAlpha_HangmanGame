"""Hangman Game - CodeAlpha Python Programming Internship (Task 1)."""

import random

# Exactly 5 predefined words
words = ["python", "laptop", "garden", "rocket", "planet"]
# Dictionary that connects each word (key) to its hint (value)
hints = {
    "python": "A popular programming language",
    "laptop": "A portable computer",
    "garden": "A place where plants and flowers grow",
    "rocket": "A vehicle that travels into space",
    "planet": "A large object that revolves around a star"
}

max_incorrect = 6
alphabet = "abcdefghijklmnopqrstuvwxyz"

secret_word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0

print("=" * 35)
print("        WELCOME TO HANGMAN")
print("=" * 35)
print("Guess the word, one letter at a time.")
print("You can make", max_incorrect, "incorrect guesses.")

while incorrect_guesses < max_incorrect:
    # Build the word, hiding letters not guessed yet
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nHint:", hints[secret_word])
    print("Word:", display_word)

    # No blanks left means the player has won
    if "_" not in display_word:
        print("\nCongratulations, YOU WIN! The word was:", secret_word)
        break

    print("Guessed letters:", ", ".join(guessed_letters))
    print("Incorrect attempts remaining:", max_incorrect - incorrect_guesses)

    guess = input("Enter a letter: ").strip().lower()

    # Check the input, then check the guess
    if len(guess) != 1 or guess not in alphabet:
        print("Invalid input. Please enter a single letter (A-Z).")
    elif guess in guessed_letters:
        print("You already guessed that letter. Try another one.")
    else:
        guessed_letters.append(guess)
        if guess in secret_word:
            print("Good guess!")
        else:
            incorrect_guesses += 1
            print("Wrong guess!")
else:
    # Runs only when the loop ends without break
    print("\nGame over, YOU LOSE! The word was:", secret_word)
