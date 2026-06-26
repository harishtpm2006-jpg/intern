---
name: python-testing
description:>
  Generate, run, and maintain pytest-based Python tests.
  Use whenever the user asks to write unit tests, set up a test suite,
  fix failing tests, or add tests for Python modules—including small exercises
  like FizzBuzz.
---

# Python Testing Skill

## Stack

- **Runner:** pytest
- **Style:** function-based tests only (`def test_*`); no `unittest.TestCase` classes
- **Location:** put tests under `tests/` in files named `test_*.py`
- **Rules:**
  - Use fixtures for shared setup and dependencies.
  - Use `@pytest.mark.parametrize` for data-driven cases.
  - Keep exactly **one assert per test function**.
  - Import the code under test from the project root (e.g. `from fizzbuzz import fizzbuzz`).

## Setup

Install pytest if it is not already available:

```bash
python -m pip install pytest
```

For new projects, create the test directory:

```bash
mkdir -p tests
```

## Writing Tests

1. Open or create `tests/test_<module>.py`.
2. Import the function/class under test.
3. Define a fixture if a resource or setup is reused by multiple tests.
4. Add parametrized test functions for multiple input/output cases.
5. Each test function must contain a single `assert` statement.

### Example: FizzBuzz

See [references/fizzbuzz-example.md](references/fizzbuzz-example.md) for a complete working test file.

## Running Tests

Run the full suite:

```bash
python -m pytest
```

Run a specific test file:

```bash
python -m pytest tests/test_fizzbuzz.py
```

Run with verbose output:

```bash
python -m pytest -v
```
