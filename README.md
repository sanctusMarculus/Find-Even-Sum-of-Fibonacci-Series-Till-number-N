## Overview

Given an integer `N`, this project:

- generates the even Fibonacci terms up to `N`
- computes their total efficiently
- exposes the solution as both a reusable Python package and a command-line tool

Instead of generating every Fibonacci number, the implementation uses the recurrence for even Fibonacci terms only:

$$
E_n = 4E_{n-1} + E_{n-2}
$$

This keeps the solution fast, elegant, and easy to maintain.

## Example

For `N = 100`, the even Fibonacci numbers are `2, 8, 34`.

Their sum is `44`.

## Project Structure

```text
.
├── LICENSE
├── README.md
├── pyproject.toml
├── src
│   └── fibonacci_even_sum
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       └── core.py
└── tests
    └── test_core.py
```

## Features

- professional Python package layout using `src/`
- clear separation between business logic and CLI code
- type hints and input validation
- fast algorithm for even Fibonacci terms only
- test coverage with standard-library `unittest`
- installable command-line entry point

## Requirements

- Python `3.11+`

## Quick Start

### 1. Create a virtual environment

```zsh
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install the project

```zsh
python -m pip install --upgrade pip
python -m pip install -e .
```

### 3. Run the CLI

```zsh
fib-even-sum 100
```

Example output:

```text
Sum of even Fibonacci numbers up to 100: 44
```

To show the contributing series too:

```zsh
fib-even-sum 100 --show-series
```

## Run as a Module

```zsh
PYTHONPATH=src python -m fibonacci_even_sum 4000000 --show-series
```

## Use in Python Code

```python
from fibonacci_even_sum import sum_even_fibonacci_up_to

result = sum_even_fibonacci_up_to(4_000_000)
print(result)
```

## Development

Run tests:

```zsh
PYTHONPATH=src python -m unittest discover -s tests -v
```

## API

### `sum_even_fibonacci_up_to(limit: int) -> int`

Returns the sum of all even Fibonacci numbers less than or equal to `limit`.

### `even_fibonacci_numbers_up_to(limit: int)`

Yields each even Fibonacci number less than or equal to `limit`.

## Validation Rules

- `limit` must be an integer
- `limit` must be greater than or equal to `0`
- invalid input raises `FibonacciInputError`

## Why This Implementation?

This repository is designed to feel like professional SWE work:

- clean architecture
- focused functions
- explicit validation
- tested behavior
- simple developer experience

## License

This project is licensed under the terms in the `LICENSE` file.


