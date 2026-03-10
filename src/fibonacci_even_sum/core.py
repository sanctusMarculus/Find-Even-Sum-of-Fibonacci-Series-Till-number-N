"""Core logic for summing even Fibonacci numbers up to a limit."""

from __future__ import annotations

from collections.abc import Iterator


class FibonacciInputError(ValueError):
    """Raised when the provided Fibonacci limit is invalid."""


def _validate_limit(limit: int) -> int:
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise FibonacciInputError("limit must be an integer")
    if limit < 0:
        raise FibonacciInputError("limit must be greater than or equal to 0")
    return limit


def even_fibonacci_numbers_up_to(limit: int) -> Iterator[int]:
    """Yield even Fibonacci numbers less than or equal to ``limit``.

    This implementation uses the recurrence relation for even Fibonacci terms:
    ``E(n) = 4 * E(n - 1) + E(n - 2)`` with starting values ``2`` and ``8``.
    """

    validated_limit = _validate_limit(limit)
    previous_even = 0
    current_even = 2

    while current_even <= validated_limit:
        yield current_even
        previous_even, current_even = current_even, (4 * current_even) + previous_even


def sum_even_fibonacci_up_to(limit: int) -> int:
    """Return the sum of even Fibonacci numbers less than or equal to ``limit``."""

    return sum(even_fibonacci_numbers_up_to(limit))
