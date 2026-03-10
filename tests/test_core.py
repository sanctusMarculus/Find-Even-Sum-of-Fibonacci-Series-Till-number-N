"""Tests for the even Fibonacci sum project."""

from __future__ import annotations

import unittest

from fibonacci_even_sum.core import (
    FibonacciInputError,
    even_fibonacci_numbers_up_to,
    sum_even_fibonacci_up_to,
)


class EvenFibonacciTests(unittest.TestCase):
    def test_even_fibonacci_numbers_up_to(self) -> None:
        test_cases = [
            (0, []),
            (1, []),
            (2, [2]),
            (10, [2, 8]),
            (34, [2, 8, 34]),
            (100, [2, 8, 34]),
        ]

        for limit, expected in test_cases:
            with self.subTest(limit=limit):
                self.assertEqual(list(even_fibonacci_numbers_up_to(limit)), expected)

    def test_sum_even_fibonacci_up_to(self) -> None:
        test_cases = [
            (0, 0),
            (1, 0),
            (2, 2),
            (10, 10),
            (34, 44),
            (4_000_000, 4_613_732),
        ]

        for limit, expected in test_cases:
            with self.subTest(limit=limit):
                self.assertEqual(sum_even_fibonacci_up_to(limit), expected)

    def test_invalid_limits_raise(self) -> None:
        for invalid_limit in (-1, 3.14, "100", True):
            with self.subTest(invalid_limit=invalid_limit):
                with self.assertRaises(FibonacciInputError):
                    list(even_fibonacci_numbers_up_to(invalid_limit))


if __name__ == "__main__":
    unittest.main()
