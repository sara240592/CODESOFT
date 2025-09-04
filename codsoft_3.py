import random
import sys

def generate_password(length):
    """
    Generate a random password consisting of lowercase letters and digits.

    Parameters:
    - length (int): The desired length of the password.

    Returns:
    - str: A randomly generated password or an error message if character set is empty.
    """
    characters = "abcdefghijklmnopqrstuvwxyz0123456789"

    if not characters:
        return "Error: No characters available for password generation."

    generated_password = ""
    for _ in range(length):
        generated_password += random.choice(characters)

    return generated_password

def main():
    """
    Run the password generator application.

    Prompts the user for a password length, generates a simple password,
    and offers to generate more passwords until the user chooses to exit.
    """
    print("\n--- Simple Python Password Generator ---")
    print("Create basic random passwords using lowercase letters and digits.")
    print("----------------------------------------")

    while True:
        try:
            # Prompt user for desired password length
            desired_length_str = input("Enter the desired password length (e.g., 8, 10, 12): ").strip()
            desired_length = int(desired_length_str)

            if desired_length <= 0:
                print("Password length must be greater than zero. Please try again.")
            else:
                # Generate and display the password
                password = generate_password(desired_length)
                print(f"\nYour new password: {password}")
                print("----------------------------------------")

                # Ask if the user wants to generate another password
                another_password = input("Would you like to generate another password? (yes/no): ").strip().lower()
                if another_password != 'yes':
                    print("Thank you for using the password generator. Goodbye!")
                    sys.exit()
        except ValueError:
            print("Invalid input. Please enter a whole number for the password length.")
        except KeyboardInterrupt:
            # Gracefully handle Ctrl+C interruption
            print("\nProgram interrupted. Exiting password generator.")
            sys.exit()

if __name__ == "__main__":
    main()
