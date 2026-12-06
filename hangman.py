"""Hangman Game — by Shabd Vyas."""
import random

WORDS = ["python", "computer", "intelligence", "developer", "algorithm", "database", "software"]

def play():
    word = random.choice(WORDS)
    guessed = set()
    lives = 6
    print("Hangman! Guess the word.")
    while lives > 0:
        display = " ".join(ch if ch in guessed else "_" for ch in word)
        print(f"\n{display}   Lives: {lives}")
        if "_" not in display:
            print("You win! The word was:", word); return
        letter = input("Guess a letter: ").strip().lower()
        if letter in guessed:
            print("Already guessed!"); continue
        guessed.add(letter)
        if letter not in word:
            lives -= 1
            print("Wrong!")
    print("Game over! The word was:", word)

if __name__ == "__main__":
    play()
