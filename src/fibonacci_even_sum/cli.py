"""Command-line interface for the even Fibonacci sum calculator."""

from __future__ import annotations

import argparse
import sys

from .core import FibonacciInputError, even_fibonacci_numbers_up_to, sum_even_fibonacci_up_to


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fib-even-sum",
        description="Calculate the sum of even Fibonacci numbers up to a given limit.",
    )
    parser.add_argument(
        "limit",
        type=int,
        help="Upper bound N. Even Fibonacci terms less than or equal to N are included.",
    )
    parser.add_argument(
        "--show-series",
        action="store_true",
        help="Print the contributing even Fibonacci terms before the total.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        series = list(even_fibonacci_numbers_up_to(args.limit))
        total = sum_even_fibonacci_up_to(args.limit)
    except FibonacciInputError as error:
        parser.exit(status=2, message=f"Error: {error}\n")

    if args.show_series:
        print("Even Fibonacci numbers:", ", ".join(map(str, series)) or "None")
    print(f"Sum of even Fibonacci numbers up to {args.limit}: {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
