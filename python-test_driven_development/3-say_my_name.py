#!/usr/bin/python3
"""
This module defines say_my_name, a function that prints
"My name is <first name> <last name>".
"""


def say_my_name(first_name, last_name=""):
    """
    Print "My name is <first_name> <last_name>".

    Args:
        first_name (str): the first name.
        last_name (str): the last name (optional).

    Raises:
        TypeError: if first_name or last_name is not a string.
    """
    if not isinstance(first_name, str):
        raise TypeError("first_name must be a string")
    if not isinstance(last_name, str):
        raise TypeError("last_name must be a string")
    print("My name is {} {}".format(first_name, last_name))
