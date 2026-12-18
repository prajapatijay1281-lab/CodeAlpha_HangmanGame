import random


words = ["python", "computer", "programming", "developer", "coding"]

secret_word = random.choice(words)

guessed_word = ["_"] * len(secret_word)
attempts = 6

guessed_letters = []

print("================================")
print("       WELCOME TO HANGMAN       ")
print("================================")

while attempts > 0 and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Incorrect attempts left:", attempts)

    if guessed_letters:
        print("Guessed letters:", ", ".join(guessed_letters))

    
    guess = input("Guess a letter: ").lower().strip()

    
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter!")
        continue

    
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)


    if guess in secret_word:
        print("Correct guess!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed_word[i] = guess

    else:
        attempts -= 1
        print("Wrong guess!")

print("\n=============================")

if "_" not in guessed_word:
    print("CONGRATULATIONS! YOU WON!")
    print("The word was:", secret_word)
else:
    print("GAME OVER! YOU LOST!")
    print("The correct word was:", secret_word)

print("==============================")
print("Thanks for playing Hangman!")