# Wordle in the terminal
# Guess the secret 5-letter word in 6 tries.
#   green  = right letter, right place
#   yellow = right letter, wrong place
#   gray   = the letter is not in the word

import os
import random

os.system("")   # makes colors work in the Windows terminal

WORDS = [
    "apple", "brain", "chair", "dream", "eagle", "flame", "grape", "heart",
    "image", "joker", "knife", "lemon", "music", "night", "ocean", "piano",
    "queen", "river", "smile", "table", "unity", "voice", "water", "youth",
    "zebra", "angle", "beach", "cloud", "dance", "earth", "field", "ghost",
    "house", "juice", "light", "money", "novel", "orbit", "paper", "quiet",
    "robot", "sugar", "tiger", "ultra", "video", "world", "pixel", "logic",
    "array", "email", "input", "debug", "class", "stack", "cache", "teams",
    "study", "exams", "essay", "quote", "story", "think", "learn", "write",
]

GREEN = "\033[42;30m"
YELLOW = "\033[43;30m"
GRAY = "\033[100;97m"
RESET = "\033[0m"

MAX_TRIES = 6


def score_guess(guess, answer):
    """Return a list with 'green', 'yellow' or 'gray' for each letter of the guess."""
    result = ["gray"] * 5
    remaining = list(answer)   # answer letters that are not matched yet

    # first pass: exact matches (green)
    for i in range(5):
        if guess[i] == answer[i]:
            result[i] = "green"
            remaining.remove(guess[i])

    # second pass: right letter in the wrong place (yellow)
    # we use up letters from "remaining" so a letter is never counted too many times
    for i in range(5):
        if result[i] == "gray" and guess[i] in remaining:
            result[i] = "yellow"
            remaining.remove(guess[i])

    return result


def show_guess(guess, result):
    colors = {"green": GREEN, "yellow": YELLOW, "gray": GRAY}
    line = ""
    for letter, color in zip(guess, result):
        line += colors[color] + " " + letter.upper() + " " + RESET + " "
    print(line)


def play():
    answer = random.choice(WORDS)
    print("\nGuess the 5-letter word. You have", MAX_TRIES, "tries.\n")

    for attempt in range(1, MAX_TRIES + 1):
        guess = input("Guess " + str(attempt) + "/" + str(MAX_TRIES) + ": ").strip().lower()

        # keep asking until the guess is valid (same attempt number)
        while len(guess) != 5 or not guess.isalpha():
            guess = input("Please type a 5-letter word: ").strip().lower()

        result = score_guess(guess, answer)
        show_guess(guess, result)

        if guess == answer:
            print("\nYou got it in", attempt, "tries!")
            return

    print("\nOut of tries. The word was", answer.upper() + ".")


def main():
    print("=== WORDLE ===")
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
