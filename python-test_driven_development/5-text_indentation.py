#!/usr/bin/python3
"""
This module defines text_indentation, a function that prints a text
with 2 new lines after each of these characters: ., ? and :
"""


def text_indentation(text):
    """
    Print text with 2 new lines after each '.', '?' and ':'.

    There is no space at the beginning or at the end of each printed line.

    Args:
        text (str): the text to print.

    Raises:
        TypeError: if text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    i = 0
    length = len(text)
    while i < length and text[i] == ' ':
        i += 1

    while i < length:
        print(text[i], end="")
        if text[i] == "\n" or text[i] in ".?:":
            if text[i] in ".?:":
                print("\n")
            i += 1
            while i < length and text[i] == ' ':
                i += 1
            continue
        i += 1
