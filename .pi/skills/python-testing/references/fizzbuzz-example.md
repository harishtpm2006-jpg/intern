# Example: FizzBuzz Pytest Tests

This is the canonical example shipped with the `python-testing` skill.
It demonstrates:

- pytest test functions (no classes)
- a fixture for capturing stdout
- parametrization for multiple input/output cases
- a single assert per test

## File: `tests/test_fizzbuzz.py`

```python
"""Pytest tests for the fizzbuzz module."""

import pytest

from fizzbuzz import fizzbuzz


@pytest.fixture
def fizzbuzz_lines(capsys):
    """Run fizzbuzz(n) and return its printed lines as a list."""

    def _run(n: int):
        fizzbuzz(n)
        return capsys.readouterr().out.strip().splitlines()

    return _run


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, ["1"]),
        (2, ["1", "2"]),
        (3, ["1", "2", "Fizz"]),
        (5, ["1", "2", "Fizz", "4", "Buzz"]),
        (
            15,
            [
                "1",
                "2",
                "Fizz",
                "4",
                "Buzz",
                "Fizz",
                "7",
                "8",
                "Fizz",
                "Buzz",
                "11",
                "Fizz",
                "13",
                "14",
                "FizzBuzz",
            ],
        ),
    ],
)
def test_fizzbuzz_outputs_expected_lines(n, expected, fizzbuzz_lines):
    assert fizzbuzz_lines(n) == expected


def test_fizzbuzz_default_outputs_100_lines(fizzbuzz_lines):
    assert len(fizzbuzz_lines(100)) == 100
```
