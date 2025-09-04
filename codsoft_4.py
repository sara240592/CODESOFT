import random
import sys

def play_game(user_score, computer_score):
    """
    Plays a single round of Rock-Paper-Scissors.
    Returns the updated user and computer scores.
    """
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)

    print("\n--- Rock, Paper, Scissors ---")
    print("Choose: rock, paper, or scissors")

    # Get and validate user input
    while True:
        user_choice = input("Your choice: ").strip().lower()
        if user_choice in choices:
            break
        print("Invalid choice. Please enter 'rock', 'paper', or 'scissors'.")

    print(f"\nYou chose: {user_choice.capitalize()}")
    print(f"Computer chose: {computer_choice.capitalize()}")

    # Determine round outcome
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print(f"Score: You {user_score} - Computer {computer_score}")
    return user_score, computer_score

def main():
    """
    Main function to run the Rock-Paper-Scissors game.
    Tracks total scores and allows repeated rounds.
    """
    user_total_score = 0
    computer_total_score = 0

    while True:
        user_total_score, computer_total_score = play_game(user_total_score, computer_total_score)

        # Ask if the user wants to play another round
        while True:
            play_again = input("\nPlay another round? (yes/no): ").strip().lower()
            if play_again == 'yes':
                break
            elif play_again == 'no':
                print("\n--- Final Score ---")
                print(f"You: {user_total_score}")
                print(f"Computer: {computer_total_score}")
                print("Thanks for playing! Goodbye!")
                sys.exit()
            else:
                print("Please type 'yes' or 'no'.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame interrupted. Goodbye!")
        sys.exit()
