"""calculator.py - A command-line calculator with history."""
import math
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def power(a, b):
    return a ** b

def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot take modulus by zero.")
    return a % b

def square_root(a):
    if a < 0:
        raise ValueError("Cannot take the square root of a negative number.")
    return math.sqrt(a)

OPERATIONS = {
    "1": ("Add", "+", add, 2),
    "2": ("Subtract", "-", subtract, 2),
    "3": ("Multiply", "*", multiply, 2),
    "4": ("Divide", "/", divide, 2),
    "5": ("Power", "^", power, 2),
    "6": ("Modulus", "%", modulus, 2),
    "7": ("Square root", "sqrt", square_root, 1),
}
def read_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("  Invalid number. Please try again.")

def show_menu():
    print("\n===== PYTHON CALCULATOR =====")
    for key, (label, _, _, _) in OPERATIONS.items():
        print(f"  {key}. {label}")
    print("  H. Show history")
    print("  C. Clear history")
    print("  0. Exit")

def pretty(number):
    """Show 5.0 as 5 and 3.14159265 as 3.141593."""
    if isinstance(number, float) and number.is_integer():
        return str(int(number))
    return str(round(number, 6))
def main():
    history = []
    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()

        if choice == "0":
            print("Goodbye!")
            break
        if choice == "h":
            if not history:
                print("  (history is empty)")
            for i, line in enumerate(history, start=1):
                print(f"  {i}. {line}")
            continue
        if choice == "c":
            history.clear()
            print("  History cleared.")
            continue
        if choice not in OPERATIONS:
            print("  Invalid choice. Pick a number from the menu.")
            continue

        label, symbol, func, operands = OPERATIONS[choice]
        try:
            if operands == 2:
                a = read_number("  First number: ")
                b = read_number("  Second number: ")
                result = func(a, b)
                record = f"{pretty(a)} {symbol} {pretty(b)} = {pretty(result)}"
            else:
                a = read_number("  Number: ")
                result = func(a)
                record = f"{symbol}({pretty(a)}) = {pretty(result)}"
        except (ZeroDivisionError, ValueError) as err:
            print(f"  Error: {err}")
            continue

        print(f"  Result: {record}")
        history.append(record)
if __name__ == "__main__":
    main()