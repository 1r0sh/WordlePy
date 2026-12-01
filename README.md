# Wordle (Python)

A simple version of the Wordle word game that runs in the terminal.
You have 6 tries to guess a secret 5-letter word. After each guess the letters
are colored: green (right place), yellow (wrong place), gray (not in the word).

## How to run
You need Python 3 installed. Then, in the project folder:

    python wordle.py

(on some systems the command is `python3 wordle.py`)

No extra libraries are needed.

## Notes
- The game picks a random word from a small list inside `wordle.py`. You can add your own words to the list.
- Any 5-letter text is accepted as a guess (there is no dictionary check).

## What I practiced
- Functions, loops and lists in Python
- Handling repeated letters correctly with two passes
- Taking user input and checking it
