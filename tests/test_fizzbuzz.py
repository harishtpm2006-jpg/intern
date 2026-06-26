"""Pytest tests for the generalized fizzbuzz module.

Follows the project testing conventions:
- pytest test functions (no classes)
- fixtures for shared resources
- parametrization for data-driven cases
- a single assert per test
- test names that clearly explain the condition
"""

import pytest

from fizzbuzz import fizzbuzz


@pytest.fixture
def run_fizzbuzz(capsys):
    """Run fizzbuzz(n, rules) and return its printed lines as a list."""

    def _run(n: int = 100, rules=None):
        fizzbuzz(n, rules=rules)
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
def test_default_rules_produce_expected_lines(n, expected, run_fizzbuzz):
    assert run_fizzbuzz(n=n) == expected


def test_default_rules_generate_requested_number_of_lines(run_fizzbuzz):
    assert len(run_fizzbuzz(n=100)) == 100


def test_custom_rules_combine_words_in_input_order(run_fizzbuzz):
    expected = [
        "1",
        "Boom",
        "3",
        "Boom",
        "5",
        "Boom",
        "Baz",
        "Boom",
        "Bam",
        "Boom",
        "11",
        "Boom",
        "13",
        "BoomBaz",
        "15",
        "Boom",
        "17",
        "BoomBam",
        "19",
        "Boom",
        "Baz",
    ]
    assert run_fizzbuzz(
        n=21,
        rules=[(2, "Boom"), (7, "Baz"), (9, "Bam")],
    ) == expected


def test_reversed_rule_order_changes_combined_word_for_common_multiples(
    run_fizzbuzz,
):
    lines = run_fizzbuzz(
        n=21,
        rules=[(7, "Baz"), (2, "Boom")],
    )
    assert lines[13] == "BazBoom"


def test_single_rule_applies_only_to_its_multiples(run_fizzbuzz):
    expected = ["1", "Boom", "3", "Boom", "5"]
    assert run_fizzbuzz(n=5, rules=[(2, "Boom")]) == expected


def test_empty_rules_print_plain_numbers(run_fizzbuzz):
    expected = ["1", "2", "3", "4", "5"]
    assert run_fizzbuzz(n=5, rules=[]) == expected


@pytest.mark.parametrize(
    "bad_divisor",
    [0, -1, -5],
    ids=["zero", "negative_one", "negative_five"],
)
def test_non_positive_divisor_raises_value_error(bad_divisor):
    with pytest.raises(ValueError, match="divisor must be a positive integer"):
        fizzbuzz(n=5, rules=[(bad_divisor, "Bad")])


def test_zero_numbers_produces_no_output(run_fizzbuzz):
    assert run_fizzbuzz(n=0) == []
