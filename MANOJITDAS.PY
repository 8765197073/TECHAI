"""
Calculator Program with Expression Evaluation
Author: Manojit Das
Features: Basic arithmetic operations, expression evaluation, text-to-speech
"""

try:
    import pyttsx3
    engine = pyttsx3.init()
    # For Mac, If you face error related to "pyobjc" when running the `init()` method:
    # Install 9.0.1 version of pyobjc: pip install pyobjc>=9.0.1
    engine.say("MY NAME IS MANOJIT DAS AND IT'S MY FIRST PROGRAM IN PYTHON IT'S AN AMAZING EXPERIENCE")
    engine.runAndWait()
except ImportError:
    print("Warning: pyttsx3 not installed. Install with: pip install pyttsx3")
except Exception as e:
    print(f"Warning: Text-to-speech initialization failed: {e}")

def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract two numbers."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers with zero-check."""
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b


def calculator():
    while True:
        print("\n--- Calculator System ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Choose an operation (1-5): ")

        if choice == "5":
            print("Exiting calculator. Goodbye!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        if choice == "1":
            print("Result:", add(num1, num2))
        elif choice == "2":
            print("Result:", subtract(num1, num2))
        elif choice == "3":
            print("Result:", multiply(num1, num2))
        elif choice == "4":
            print("Result:", divide(num1, num2))


def expression_calculator():
    """Evaluate mathematical expressions entered by user."""
    print("Type 'exit' to quit")

    while True:
        expr = input("Enter expression: ")

        if expr.lower() == "exit":
            print("Calculator closed.")
            break

        try:
            result = eval(expr)
            print("Result:", result)
        except Exception as e:
            print("Error:", e)


def main():
    """Main menu to choose between calculators."""
    while True:
        print("\n=== Calculator Menu ===")
        print("1. Basic Calculator (Addition, Subtraction, Multiplication, Division)")
        print("2. Expression Calculator (Evaluate math expressions)")
        print("3. Exit")

        menu_choice = input("Choose an option (1-3): ")

        if menu_choice == "1":
            calculator()
        elif menu_choice == "2":
            expression_calculator()
        elif menu_choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()




