"""
Project 01: Interactive Calculator & Unit Converter
Requirements: Python 3.10+, standard library only.

Run:
    python calculator.py

Currency rates below are sample rates, not live market rates.
Update CURRENCY_RATES when you need current exchange rates.
"""

import math

# Keep conversion factors in one place so they are easy to update.
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}

# Approximate sample rates: number of currency units per 1 INR.
# These are intentionally offline/static so the program runs without an API.
CURRENCY_RATES = {
    "INR": 1.0,
    "USD": 1 / 83.0,
    "EUR": 1 / 90.0,
    "GBP": 1 / 105.0,
}


def read_number(prompt):
    """Read a finite number; keep asking when the input is invalid."""
    while True:
        raw_value = input(prompt).strip()
        try:
            number = float(raw_value)
            if not math.isfinite(number):
                print("Please enter a finite number.")
                continue
            return number
        except ValueError:
            print("Invalid input. Please enter a number, for example 12 or 3.5.")


def read_choice(prompt, valid_choices):
    """Read a menu choice and validate it."""
    while True:
        choice = input(prompt).strip()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please select one of:", ", ".join(valid_choices))


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers safely."""
    if b == 0:
        return "Cannot divide by zero."
    return a / b


def km_to_miles(kilometres):
    """Convert kilometres to miles."""
    return kilometres * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def kg_to_pounds(kilograms):
    """Convert kilograms to pounds."""
    return kilograms * CONVERSION_FACTORS["kg_to_pounds"]


def convert_currency(amount, source_currency, target_currency):
    """Convert currencies using the sample INR-based rates above."""
    source_currency = source_currency.upper()
    target_currency = target_currency.upper()

    if source_currency not in CURRENCY_RATES:
        return None
    if target_currency not in CURRENCY_RATES:
        return None

    amount_in_inr = amount / CURRENCY_RATES[source_currency]
    return amount_in_inr * CURRENCY_RATES[target_currency]


def currency_converter():
    """Ask for amount and currency codes, then display the conversion."""
    print("\nSupported currencies:", ", ".join(CURRENCY_RATES))
    amount = read_number("Enter amount: ")
    source = input("Convert from (INR/USD/EUR/GBP): ").strip().upper()
    target = input("Convert to (INR/USD/EUR/GBP): ").strip().upper()

    result = convert_currency(amount, source, target)
    if result is None:
        print("Unsupported currency. Please use INR, USD, EUR or GBP.")
    else:
        print(f"Result: {amount:.2f} {source} = {result:.2f} {target}")
        print("Note: This uses sample rates stored in the program, not live rates.")


def unit_conversion_menu():
    """Display unit and currency conversion options."""
    while True:
        print("\n--- CONVERSION MENU ---")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Currency Conversion")
        print("5. Back to Main Menu")

        choice = read_choice("Choose an option (1-5): ", {"1", "2", "3", "4", "5"})

        if choice == "1":
            value = read_number("Enter distance in kilometres: ")
            print(f"Result: {value:.4f} km = {km_to_miles(value):.4f} miles")
        elif choice == "2":
            value = read_number("Enter temperature in Celsius: ")
            print(f"Result: {value:.2f} C = {celsius_to_fahrenheit(value):.2f} F")
        elif choice == "3":
            value = read_number("Enter weight in kilograms: ")
            print(f"Result: {value:.4f} kg = {kg_to_pounds(value):.4f} pounds")
        elif choice == "4":
            currency_converter()
        else:
            return


def arithmetic_operation(choice):
    """Read two numbers and perform the selected arithmetic operation."""
    first = read_number("Enter the first number: ")
    second = read_number("Enter the second number: ")

    if choice == "1":
        result = add(first, second)
    elif choice == "2":
        result = subtract(first, second)
    elif choice == "3":
        result = multiply(first, second)
    else:
        result = divide(first, second)

    print("Result:", result)


def main():
    """Run the main menu until the user chooses Quit."""
    while True:
        print("\n========== INTERACTIVE CALCULATOR ==========")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Convert Units / Currency")
        print("6. Quit")

        choice = read_choice("Choose an option (1-6): ", {"1", "2", "3", "4", "5", "6"})

        if choice == "6":
            print("Thank you for using the calculator. Goodbye!")
            break
        elif choice in {"1", "2", "3", "4"}:
            arithmetic_operation(choice)
        elif choice == "5":
            unit_conversion_menu()


if __name__ == "__main__":
    main()
