import random

# Predefined word list
words = ["python", "intern", "code", "hangman", "developer"]

# Select random word
word = random.choice(words)

# Create empty display
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

# Display blank word
display_word = ["_"] * len(word)

print("🎮 Welcome to Hangman Game!")
print("Guess the word letter by letter.")
print("You have", max_wrong, "wrong guesses allowed.\n")

# Game loop
while wrong_guesses < max_wrong and "_" in display_word:
    
    print("Word:", " ".join(display_word))
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed letters:", guessed_letters)
    
    guess = input("\nEnter a letter: ").lower()
    
    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter a single valid letter.\n")
        continue
    
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.\n")
        continue
    
    guessed_letters.append(guess)
    
    # Check if correct guess
    if guess in word:
        print("✅ Correct guess!\n")
        
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
    else:
        wrong_guesses += 1
        print("❌ Wrong guess!\n")

# Game result
if "_" not in display_word:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Game Over! The word was:", word)
