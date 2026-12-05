#!/usr/bin/python3
"""Unittest for max_integer([..])
"""
import unittest
max_integer = __import__('6-max_integer').max_integer


class TestMaxInteger(unittest.TestCase):
    """Tests for the max_integer function."""

    def test_ordered_list(self):
        """Max at the end."""
        self.assertEqual(max_integer([1, 2, 3, 4]), 4)

    def test_unordered_list(self):
        """Max in the middle."""
        self.assertEqual(max_integer([1, 3, 4, 2]), 4)

    def test_max_at_beginning(self):
        """Max at the beginning."""
        self.assertEqual(max_integer([4, 3, 2, 1]), 4)

    def test_empty_list(self):
        """Empty list returns None."""
        self.assertIsNone(max_integer([]))

    def test_no_argument(self):
        """No argument returns None."""
        self.assertIsNone(max_integer())

    def test_one_element(self):
        """List with one element."""
        self.assertEqual(max_integer([7]), 7)

    def test_negative_numbers(self):
        """Only negative numbers."""
        self.assertEqual(max_integer([-1, -2, -3, -4]), -1)

    def test_mixed_numbers(self):
        """Negative and positive numbers."""
        self.assertEqual(max_integer([-5, 0, 9, 3]), 9)

    def test_duplicates(self):
        """Repeated max value."""
        self.assertEqual(max_integer([1, 4, 2, 4]), 4)

    def test_all_equal(self):
        """All elements are the same."""
        self.assertEqual(max_integer([5, 5, 5]), 5)

    def test_floats(self):
        """List of floats."""
        self.assertEqual(max_integer([1.5, 2.5, 0.5]), 2.5)

    def test_ints_and_floats(self):
        """Ints and floats mixed."""
        self.assertEqual(max_integer([1, 2.5, 2]), 2.5)

    def test_string(self):
        """A string returns its biggest character."""
        self.assertEqual(max_integer("Holberton"), "t")

    def test_list_of_strings(self):
        """A list of strings returns the biggest string."""
        self.assertEqual(max_integer(["a", "abc", "b"]), "b")

    def test_empty_string(self):
        """An empty string returns None."""
        self.assertIsNone(max_integer(""))

    def test_none(self):
        """None raises a TypeError."""
        with self.assertRaises(TypeError):
            max_integer(None)

    def test_mixed_types(self):
        """Ints and strings mixed raise a TypeError."""
        with self.assertRaises(TypeError):
            max_integer([1, "2", 3])


if __name__ == '__main__':
    unittest.main()
