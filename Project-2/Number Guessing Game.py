#!/usr/bin/env python3
import random

def get_difficulty():
    print("\nChoose Difficulty Level:")
    print("1. Easy (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard (1-200)")
    while True:
        choice = input("\nEnter choice (1-3): ").strip()
        if choice == '1':
            return 50, "Easy"
        elif choice == '2':
            return 100, "Medium"
        elif choice == '3':
            return 200, "Hard"
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

def play_game(max_range, difficulty):
    secret_number = random.randint(1, max_range)
    attempts = 0
    print(f"\n{'='*50}")
    print(f"Difficulty: {difficulty} | Range: 1-{max_range}")
    print(f"{'='*50}")
    print("I'm thinking of a number. Can you guess it?\n")
    while True:
        try:
            guess = input("Enter your guess: ").strip()
            if not guess:
                print("Please enter a number!")
                continue
            guess = int(guess)
            if guess < 1 or guess > max_range:
                print(f"Please guess between 1 and {max_range}!")
                continue
            attempts += 1
            if guess < secret_number:
                print("📈 Too low! Try higher.")
            elif guess > secret_number:
                print("📉 Too high! Try lower.")
            else:
                print(f"\n🎉 Congratulations! You guessed it!")
                print(f"The number was {secret_number}")
                print(f"Attempts taken: {attempts}")
                return attempts
        except ValueError:
            print("Invalid input! Please enter a valid number.")
        except KeyboardInterrupt:
            print("\n\nGame interrupted!")
            return None

def display_menu():
    print("\n" + "="*50)
    print("        NUMBER GUESSING GAME")
    print("="*50)

def main():
    best_score = None
    play_again = True
    display_menu()
    while play_again:
        max_range, difficulty = get_difficulty()
        attempts = play_game(max_range, difficulty)
        if attempts is not None:
            if best_score is None or attempts < best_score:
                best_score = attempts
                print(f"🏆 New Best Score: {best_score} attempts!")
            else:
                print(f"🏆 Best Score: {best_score} attempts")
        while True:
            replay = input("\nPlay again? (y/n): ").strip().lower()
            if replay in ['y', 'yes']:
                play_again = True
                break
            elif replay in ['n', 'no']:
                play_again = False
                break
            else:
                print("Please enter 'y' or 'n'")
    print("\n" + "="*50)
    if best_score is not None:
        print(f"Your Best Score: {best_score} attempts")
    print("Thanks for playing! Goodbye!")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()