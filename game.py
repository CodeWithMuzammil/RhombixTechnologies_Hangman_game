import random

words = ["python", "flutter", "dart", "hangman", "developer"]

word = random.choice(words)
guessed_letters = []
attempts = 6

display = ["_"] * len(word)

print("=== Welcome to Hangman ===")

while attempts > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong guess!")

if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The word was:", word)