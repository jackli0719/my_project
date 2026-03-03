"""Mathematical operations utility class.

This module provides a Calculator class with static methods for basic
arithmetic operations including addition, multiplication, exponentiation,
and division.
"""

from __future__ import annotations

from typing import Union


class Calculator:
    """A simple calculator for basic operations.

    The Calculator class uses static methods to perform mathematical
    operations without requiring an instance to be created.
    """

    @staticmethod
    def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Add two numbers.

        Args:
            a: First number (int or float)
            b: Second number (int or float)

        Returns:
            The sum of a and b

        Examples:
            >>> Calculator.add(3, 4)
            7
            >>> Calculator.add(2.5, 1.5)
            4.0
        """
        return a + b

    @staticmethod
    def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            The product of a and b
        """
        return a * b

    @staticmethod
    def power(base: Union[int, float], exponent: int) -> Union[int, float]:
        """Raise a number to a power.

        Args:
            base: The base number
            exponent: The exponent (must be an integer)

        Returns:
            base raised to the power of exponent

        Examples:
            >>> Calculator.power(2, 8)
            256
        """
        return base ** exponent

    @staticmethod
    def divide(a: Union[int, float], b: Union[int, float]) -> float:
        """Divide two numbers.

        Args:
            a: The dividend
            b: The divisor

        Returns:
            The quotient a / b

        Raises:
            ZeroDivisionError: If b is zero

        Examples:
            >>> Calculator.divide(20, 4)
            5.0
            >>> Calculator.divide(10, 0)
            Traceback (most recent call last):
                ...
            ZeroDivisionError: Cannot divide by zero
        """
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
