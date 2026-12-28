# Hangman Game 🎮

This is a simple Hangman game that I created using Python as **Task 1 of my CodeAlpha Python Programming Internship**.

The player has to guess the hidden word one letter at a time. I also added a hint for every word so that the game is easier and more fun to play.

## About the Game

The program randomly chooses one word from a list of 5 words. A hint is shown to help the player guess the word.

The player gets a maximum of **6 wrong guesses**. If all the letters are guessed before the attempts run out, the player wins.

## Features

- Randomly selects a word
- Gives a hint for the word
- Player guesses one letter at a time
- Shows the correctly guessed letters
- Keeps track of letters already guessed
- Gives 6 chances for wrong guesses
- Checks invalid inputs
- Shows whether the player wins or loses

## What I Used

While making this project, I worked with some basic Python concepts:

- Lists and dictionaries
- Strings
- `random` module
- `while` and `for` loops
- `if-elif-else`
- User input
- Input validation

## How to Run

Make sure Python is installed on your computer.

Download or clone this repository and run:

```bash
python hangman.py
```

Then just follow the instructions shown in the terminal.

## How to Play

1. Read the hint.
2. Look at the number of blank spaces in the word.
3. Enter one letter at a time.
4. If your guess is correct, the letter will appear in the word.
5. If your guess is wrong, you will lose one attempt.
6. Guess the complete word before your 6 incorrect attempts are used.

## Project Files

```text
CodeAlpha_HangmanGame/
├── hangman.py
└── README.md
```

## What I Learned

This project helped me practice Python basics in a practical way. I learned how to use loops and conditions together, randomly select values, take user input, validate it, and keep track of the player's guesses.

It was also a good way for me to understand how simple Python concepts can be combined to build a complete working game.

## Author

**Mehak Negi**  
Python Programming Intern at CodeAlpha
