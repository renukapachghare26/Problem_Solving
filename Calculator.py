def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: cannot divide by zero"
    return a / b


def power(a, b):
    return a ** b


def modulus(a, b):
    if b == 0:
        return "Error: cannot take modulus by zero"
    return a % b


operations = {
    "1": ("Add", add),
    "2": ("Subtract", subtract),
    "3": ("Multiply", multiply),
    "4": ("Divide", divide),
    "5": ("Power", power),
    "6": ("Modulus", modulus),
}


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    print("=== Simple Calculator ===")
    while True:
        print("\nChoose an operation:")
        for key, (name, _) in operations.items():
            print(f"  {key}. {name}")
        print("  0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if choice not in operations:
            print("Invalid choice, try again.")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        name, func = operations[choice]
        print(f"{name} result: {func(a, b)}")


if __name__ == "__main__":
    main()

    