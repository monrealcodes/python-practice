from decimal import Decimal, InvalidOperation


def get_number(prompt):

    while True:
        try:
            return Decimal(input(prompt))
        except InvalidOperation:
            print("Invalid input. Please enter a number.")


def calculate(num1, num2, operator):


    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return num1 / num2


def main():


    print("================================")
    print("       PYTHON CALCULATOR")
    print("================================")

    while True:
        operator = input(
            "\nChoose an operator (+, -, *, /) or Q to quit: "
        ).strip()

        if operator.lower() == "q":
            print("Thank you for using the calculator!")
            break

        if operator not in ["+", "-", "*", "/"]:
            print("Invalid operator. Try again.")
            continue

        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")

        try:
            result = calculate(num1, num2, operator)
            print(f"Result: {result}")

        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()