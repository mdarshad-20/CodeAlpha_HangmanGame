import random
 
def hangman():
    words = ["python", "developer", "intern", "github", "program"]
    word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6
 
    print("=" * 40)
    print("       Welcome to Hangman Game!")
    print("=" * 40)
 
    while incorrect_guesses < max_incorrect:
        # Display current word state
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
 
        print(f"\nWord: {display_word}")
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
 
        # Check if word is fully guessed
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word:", word)
            break
 
        # Get player input
        guess = input("Enter a letter: ").lower()
 
        if len(guess) != 1 or not guess.isalpha():
            print("⚠ Please enter a single valid letter.")
            continue
 
        if guess in guessed_letters:
            print("⚠ You already guessed that letter!")
            continue
 
        guessed_letters.append(guess)
 
        if guess in word:
            print(f"✅ Good guess! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"❌ Wrong! '{guess}' is not in the word.")
 
    else:
        print(f"\n💀 Game Over! The word was: {word}")
 
    print("\nThanks for playing Hangman!")
 
if __name__ == "__main__":
    hangman()
 

