"""Interactive command-line calculator and unit converter."""


CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the result of subtracting b from a."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b, or return a clear message when b is zero."""
    if b == 0:
        return "Cannot divide by zero."
    return a / b


def km_to_miles(km):
    """Convert kilometres to miles."""
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    """Convert degrees Celsius to degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


def kg_to_pounds(kg):
    """Convert kilograms to pounds."""
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


def read_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, for example 12 or 3.5.")


def read_menu_choice():
    """Return a valid menu choice from 1 through 6."""
    while True:
        choice = input("Choose an option: ").strip()
        if choice in {"1", "2", "3", "4", "5", "6"}:
            return choice
        print("Please pick a number from 1 to 6.")


def run_unit_conversion():
    """Show conversion choices and run the selected conversion."""
    print("\n1) Kilometres to miles")
    print("2) Celsius to Fahrenheit")
    print("3) Kilograms to pounds")
    print("4) Back")

    while True:
        choice = input("Choose a conversion: ").strip()
        if choice == "1":
            value = read_number("Kilometres: ")
            print("Result:", km_to_miles(value), "miles")
            return
        if choice == "2":
            value = read_number("Celsius: ")
            print("Result:", celsius_to_fahrenheit(value), "F")
            return
        if choice == "3":
            value = read_number("Kilograms: ")
            print("Result:", kg_to_pounds(value), "pounds")
            return
        if choice == "4":
            return
        print("Please pick a number from 1 to 4.")


def main():
    """Run the menu until the user chooses to quit."""
    while True:
        print(
            "\n1) Add\n"
            "2) Subtract\n"
            "3) Multiply\n"
            "4) Divide\n"
            "5) Convert units\n"
            "6) Quit"
        )
        choice = read_menu_choice()

        if choice == "6":
            print("Goodbye!")
            break

        if choice in {"1", "2", "3", "4"}:
            first = read_number("First number: ")
            second = read_number("Second number: ")

            if choice == "1":
                result = add(first, second)
            elif choice == "2":
                result = subtract(first, second)
            elif choice == "3":
                result = multiply(first, second)
            else:
                result = divide(first, second)

            print("Result:", result)
        elif choice == "5":
            run_unit_conversion()


if __name__ == "__main__":
    main()
