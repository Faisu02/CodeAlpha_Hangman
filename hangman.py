import random

def get_random_word():
    # Predefined list of 5 words as per internship scope
    words = ["python", "coding", "alpha", "script", "laptop"]
    return random.choice(words)

def play_hangman():
    word = get_random_word()
    guessed_letters = set()
    incorrect_guesses = 0
    max_turns = 6 # Limit incorrect guesses to 6

    print("=============================================")
    print("Welcome to the Hangman Game!")
    print("=============================================")
    print(f"Guess the word! It has {len(word)} letters.")

    while incorrect_guesses < max_turns:
        # Display the current state of the word
        display_word = [letter if letter in guessed_letters else "_" for letter in word]
        print("\nWord: " + " ".join(display_word))
        print(f"Incorrect guesses left: {max_turns - incorrect_guesses}")

        # Take user input
        guess = input("Guess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue

        # Add to guessed letters
        guessed_letters.add(guess)

        # Check if the letter is in the word
        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
            # Check if user won
            if all(letter in guessed_letters for letter in word):
                print(f"\nCongratulations! You guessed the word: {word}")
                break
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            incorrect_guesses += 1

    else:
        print(f"\nGame Over! You ran out of turns. The word was: {word}")

if __name__ == "__main__":
    play_hangman()