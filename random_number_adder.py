#!/usr/bin/env python3
"""
Random Number Adder
Adds two random numbers less than 10
"""

import random


def add_random_numbers():
    """Generate two random numbers less than 10 and add them together."""
    # Generate two random numbers between 0 and 9 (inclusive)
    number1 = random.randint(0, 9)
    number2 = random.randint(0, 9)

    # Calculate the sum
    result = number1 + number2

    # Display the results
    print(f"First random number: {number1}")
    print(f"Second random number: {number2}")
    print(f"Sum: {number1} + {number2} = {result}")

    return result


if __name__ == "__main__":
    print("Random Number Adder")
    print("-" * 30)
    add_random_numbers()
