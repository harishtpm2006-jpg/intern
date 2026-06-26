"""A generalized FizzBuzz implementation using Python generators.

Each word rule is modeled as a stream. The streams are "added" together via
element-wise concatenation to produce the final label stream. If a label is
empty for a given number, the number itself is printed instead.
"""

from __future__ import annotations

from collections.abc import Iterable


def word_stream(divisor: int, word: str):
    """Yield ``word`` for every multiple of ``divisor``, otherwise yield ""."""
    if divisor <= 0:
        raise ValueError(f"divisor must be a positive integer, got {divisor}")

    n = 1
    while True:
        yield word if n % divisor == 0 else ""
        n += 1


def add_streams(*streams: Iterable[str]):
    """Add streams by concatenating their elements position by position.

    If no streams are provided, yields the empty string forever.
    """
    iterators = [iter(stream) for stream in streams]
    while True:
        if iterators:
            yield "".join(next(iterator) for iterator in iterators)
        else:
            yield ""


def fizzbuzz(
    n: int = 100,
    rules: Iterable[tuple[int, str]] | None = None,
) -> None:
    """Print a FizzBuzz sequence up to ``n`` using ``rules``.

    Args:
        n: How many numbers to print (from 1 to ``n``).
        rules: Ordered ``(divisor, word)`` pairs. Earlier rules appear first
            in combined output. Defaults to ``[(3, "Fizz"), (5, "Buzz")]``.
    """
    if rules is None:
        rules = [(3, "Fizz"), (5, "Buzz")]

    word_streams = [word_stream(divisor, word) for divisor, word in rules]
    combined_labels = add_streams(*word_streams)

    for i in range(1, n + 1):
        label = next(combined_labels)
        print(label or i)


if __name__ == "__main__":
    fizzbuzz()
