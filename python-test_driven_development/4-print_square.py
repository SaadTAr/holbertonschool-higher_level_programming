#!/usr/bin/python3
"""
This module defines print_square, a function that prints
a square with the character #.
"""


def print_square(size):
    """
    Print a square of # characters.

    Args:
        size (int): the length of one side of the square.

    Raises:
        TypeError: if size is not an integer (including negative floats).
        ValueError: if size is less than 0.
    """
    if type(size) is not int:
        raise TypeError("size must be an integer")
    if size < 0:
        raise ValueError("size must be >= 0")
    for _ in range(size):
        print("#" * size)
