# Implementation Plan: Generalized FizzBuzz with Streams

## Goal

Refactor the existing `fizzbuzz` implementation so it supports any number of
custom multiple-to-word mappings. The rules must be applied in the order they
are supplied, and the implementation must use Python generators and the
**addition of streams** concept.

Example mapping:

```text
2 -> Boom
7 -> Baz
9 -> Bam
```

Expected output begins:

```text
1 Boom 3 Boom 5 Boom Baz Boom Bam Boom 11 Boom 13 BoomBaz 15 Boom 17 BoomBam 19 Boom Baz ...
```

If `7 -> Baz` were listed before `2 -> Boom`, `14` should produce `BazBoom`.

---

## 1. API Design

Update `fizzbuzz` to accept ordered custom rules while keeping the existing
default behavior.

**Proposed signature:**

```python
def fizzbuzz(
    n: int = 100,
    rules: Iterable[tuple[int, str]] | None = None,
) -> None
```

- `rules` is an ordered sequence of `(divisor, word)` pairs.
- Earlier rules appear before later rules in the combined output.
- If `rules` is omitted, use the default mapping to preserve current behavior:
  `[(3, "Fizz"), (5, "Buzz")]`.

---

## 2. Stream Helpers

Introduce small generator functions to model each rule as a lazy stream.

| Helper | Purpose |
|--------|---------|
| `word_stream(divisor, word)` | Yields `word` for every multiple of `divisor` and `""` otherwise, across the natural numbers `1, 2, 3, ...`. |
| `add_streams(*streams)` | Pulls one value from each input stream and concatenates them in order. This is the **addition of streams** operation. |
| `number_stream(n)` | Yields `"1", "2", ..., "n"` as string values for fallback output. |

### 2.1 Why generators?

Generators produce values one at a time on demand. This matches the idea of a
mathematical stream: an ordered, possibly infinite sequence where each element
is computed only when requested.

### 2.2 Why stream addition?

Stream addition combines two or more streams element by element into a new
stream. For FizzBuzz, concatenation is the natural "addition" operation:

- `"" + ""` → `""`
- `"Fizz" + ""` → `"Fizz"`
- `"" + "Buzz"` → `"Buzz"`
- `"Fizz" + "Buzz"` → `"FizzBuzz"`

Because `""` is the identity for string concatenation, a word stream can stay
silent (yield `""`) for numbers where its rule does not apply, and the final
combined stream tells us whether any rule fired.

---

## 3. Core Algorithm

1. For each `(divisor, word)` in `rules`, create a `word_stream`.
2. Add all word streams with `add_streams` to produce one combined
   `label_stream`.
3. Iterate through positions `1` to `n`.
4. At each position, pull the next label from `label_stream`.
5. If the label is the empty string, output the current number.
6. Otherwise, output the label.
7. Print each result.

### 3.1 Benefits of this design

- Adding a new rule only means adding one more stream.
- Rule order is preserved because stream concatenation is order-sensitive.
- Combinations like `14 -> BoomBaz` or `14 -> BazBoom` emerge automatically from
the addition step, with no special-case logic.

---

## 4. Step-by-Step Refactoring Plan

1. **Add `word_stream(divisor, word)` helper.**
   - Use a `while True` loop and `yield` inside the generator.
   - Yield `word` when the counter is divisible by `divisor`, otherwise yield `""`.

2. **Add `add_streams(*streams)` helper.**
   - Use `zip(*streams)` to pull one item from each stream in parallel.
   - Concatenate the items in input order and yield the result.

3. **Add number/fallback handling.**
   - Either create a `number_stream(n)` helper or format the current integer
     inline when the combined label is empty.

4. **Rewrite `fizzbuzz` to use the helpers.**
   - Build word streams from the provided rules.
   - Combine them with `add_streams`.
   - Print the fallback number or the generated label for each position.

5. **Add defensive input validation.**
   - Reject divisors less than or equal to zero.
   - Allow empty rule lists so the function can simply print numbers.

6. **Update tests.**
   - Keep existing default-rule tests passing.
   - Add parametrized tests for custom rules, order dependence, single rules,
     and empty rules.

7. **Run validation.**
   - Execute `python -m pytest -v`.
   - Confirm all tests pass.

---

## 5. Test Plan

### 5.1 Existing tests to keep

- Default FizzBuzz output for `n = 15`.
- Default FizzBuzz produces exactly `n` lines.

These should still pass because the default rules remain
`[(3, "Fizz"), (5, "Buzz")]`.

### 5.2 New tests to add

- **Custom rules example:**
  `[(2, "Boom"), (7, "Baz"), (9, "Bam")]` and verify the expected prefix.
- **Order dependence:**
  Reversing `Boom` and `Baz` should make `14` produce `BazBoom`.
- **Single rule:**
  Only `[(2, "Boom")]` should mark even numbers and print numbers otherwise.
- **Empty rules:**
  No rules should print plain numbers.
- **Invalid divisor:**
  Passing a divisor of `0` or a negative divisor should raise a clear exception.

All tests should continue to follow the project conventions: function-based,
one assert per test, fixtures where helpful, and parametrization for data-driven
cases.

---

## 6. Acceptance Criteria

- [ ] `fizzbuzz` accepts any ordered mapping of divisors to words.
- [ ] Output follows the order of input rules.
- [ ] Default behavior (`n = 100`, Fizz/Buzz rules) is preserved.
- [ ] Implementation uses Python generators and stream addition.
- [ ] All existing and new tests pass.
- [ ] Test conventions remain consistent: function-based tests, one assert per
      test, fixtures, and parametrization where appropriate.
