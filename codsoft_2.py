def add(x, y):
    """Return the sum of two numbers."""
    return x + y

def subtract(x, y):
    """Return the difference between two numbers."""
    return x - y

def multiply(x, y):
    """Return the product of two numbers."""
    return x * y

def divide(x, y):
    """Return the result of dividing x by y. Handles division by zero."""
    if y == 0:
        return "Oops! Division by zero is not allowed."
    return x / y

def main():
    """Runs a simple interactive calculator program."""
    print("\n--- Welcome to the Simple Calculator! ---")
    print("Select an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("----------------------------------------")

    while True:
        operation_choice = input("Enter your choice (1, 2, 3, or 4): ").strip()

        if operation_choice in ('1', '2', '3', '4'):
            try:
                first_number = float(input("Enter the first number: "))
                second_number = float(input("Enter the second number: "))
            except ValueError:
                print("Invalid input. Please enter valid numerical values.")
                continue

            if operation_choice == '1':
                print(f"Result: {first_number} + {second_number} = {add(first_number, second_number)}")
            elif operation_choice == '2':
                print(f"Result: {first_number} - {second_number} = {subtract(first_number, second_number)}")
            elif operation_choice == '3':
                print(f"Result: {first_number} * {second_number} = {multiply(first_number, second_number)}")
            elif operation_choice == '4':
                calculation_result = divide(first_number, second_number)
                print(f"Result: {first_number} / {second_number} = {calculation_result}")

            # Prompt for another calculation
            continue_calculating = input("Would you like to perform another calculation? (yes/no): ").strip().lower()
            if continue_calculating != 'yes':
                print("Thank you for using the Simple Calculator. Goodbye!")
                break
        else:
            print("Invalid choice. Please select a number between 1 and 4.")

if __name__ == "__main__":
    main()
