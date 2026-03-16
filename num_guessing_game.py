import random

def play_game():
    print("Welcome to the Number Guessing Game!")
    
    # Random number between 1 and 100
    lower_bound = 1
    upper_bound = 100
    secret_number = random.randint(lower_bound, upper_bound)
    
    # Limited attempts
    max_attempts = 7
    attempts = 0
    
    print(f"I'm thinking of a number between {lower_bound} and {upper_bound}.")
    print(f"You have {max_attempts} attempts to guess it.")
    
    while attempts < max_attempts:
        try:
            guess_str = input(f"\nAttempt {attempts + 1}/{max_attempts} - Enter your guess: ")
            guess = int(guess_str.strip())
        except ValueError:
            print("Please enter a valid integer.")
            continue
            
        attempts += 1
        
        if guess == secret_number:
            print(f"Congratulations! You guessed the number {secret_number} in {attempts} attempts!")
            return
        elif guess < secret_number:
            print("Hint: Your guess is too low.")
        else:
            print("Hint: Your guess is too high.")
            
        # Additional hint if close
        if abs(secret_number - guess) <= 5 and guess != secret_number:
            print("Bonus Hint: You are very close! (within 5)")
            
    print(f"\nGame Over! You've run out of attempts.")
    print(f"The secret number was {secret_number}.")

if __name__ == "__main__":
    while True:
        play_game()
        play_again = input("\nWould you like to play again? (yes/no): ").lower().strip()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing! Goodbye.")
            break
