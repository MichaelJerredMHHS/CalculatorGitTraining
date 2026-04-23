"""Entry point for the simple calculator application."""

from calculator import add, subtract, multiply, divide


def parse_number(value: str) -> float:
    try:
        return float(value)
    except ValueError as exc:
        raise ValueError(f"Invalid number: {value}") from exc


def main() -> None:
    print("Simple calculator")

    first = parse_number(input("Enter first number: ").strip())
    operator = input("Enter operation (+, -, *, /): ").strip()
    second = parse_number(input("Enter second number: ").strip())

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    if operator not in operations:
        print("Unsupported operator. Use +, -, *, or /.")
        return

    result = operations[operator](first, second)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
