"""Main application module."""

from calculator import Calculator

def greet(name: str) -> None:
    """Print a greeting message."""
    print(f'Hello, {name}!')

def main() -> None:
    """Execute the main application logic."""
    greet('World')

    calculator = Calculator()
    result = calculator.add(5, 3)
    print(f'Sum: {result}')

    product = calculator.multiply(4, 6)
    print(f'Product: {product}')

    power = calculator.power(2, 8)
    print(f'2^8: {power}')

    try:
        quotient = calculator.divide(20, 4)
        print(f'20/4: {quotient}')
    except ZeroDivisionError as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()

