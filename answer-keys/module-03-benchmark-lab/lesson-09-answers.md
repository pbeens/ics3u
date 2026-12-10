# Module 3, Lesson 9 — Answers

**Lesson:** Debugging a Loop · **Expectations:** A4.1, A4.4, B4.5

Teacher-only. Do not publish or link from the site.

## Review

1. It sends a value back to the line that called the function, and ends the function.
2. 1 to 9: nine numbers.
3. Syntax, run-time, and logic errors. A logic error gives no error message.

Opening problem: trace the loop by hand, or add a debug print that shows each number tested and whether it counted. (It's Broken 2, later in the lesson.)

## Teach

### `l09_off_by_one.py`

`Total: 45`. `range(1, 10)` stops at 9; it should be `range(1, 11)`.

### `l09_print_debug.py`

```text
DEBUG n = 1 total = 0
DEBUG n = 2 total = 1
DEBUG n = 3 total = 3
DEBUG n = 4 total = 6
DEBUG n = 5 total = 10
DEBUG n = 6 total = 15
DEBUG n = 7 total = 21
DEBUG n = 8 total = 28
DEBUG n = 9 total = 36
Total: 45
```

The last debug line shows `n = 9`: 10 is never added.

## Predict, Then Step: A Trace Table (`l09_trace_table.py`)

| `i` | `x` |
|---|---|
| (start) | 1 |
| 0 | 2 |
| 1 | 5 |
| 2 | 12 |
| 3 | 27 |

Output: `27`.

## Investigate: Three Broken Benchmarks

| | Output | Bug | Fix | Good method |
|---|---|---|---|---|
| **Broken 1** (`l09_broken_1.py`) | `Median: 0.047` | The list isn't sorted, so the middle item isn't the median | `runs.sort()` before line 3 | Checking against the comment (or a debug print of `runs`) |
| **Broken 2** (`l09_broken_2.py`) | `Primes: 5` | Off by one: `range(2, 13)` never tests 13 | `range(2, 14)` | A debug print of `n` in the outer loop |
| **Broken 3** (`l09_broken_3.py`) | Never stops (the box stops after 2,000 steps) | `i` never changes, so `i < len(laps)` is always true | `i += 1` inside the loop | A debug print of `i` and `total` |

Fixed outputs: `Median: 0.052`, `Primes: 6`, `Average: 12.04`.

With `while i <= len(laps):` (after adding `i += 1`), the loop asks for `laps[5]`: `IndexError: list index out of range` on line 6.

A `for` loop avoids Broken 3 completely:

```python
for lap in laps:
    total += lap
```

## Modify

Prints 2, 4, 6, 8: `range()` stops before 10. Two fixes: `range(2, 11, 2)` (or `range(2, 12, 2)`), or a `while` loop:

```python
n = 2
while n <= 10:
    print(n)
    n += 2
```

(Also accepted: `for n in range(1, 6): print(n * 2)`.)

## Make

Three fixed programs, each starting with a comment like `# Debug print; off by one in range(); changed 13 to 14`. The debug print in `median_of_three` should show three times, sorted, with the middle one returned.

## Exit Ticket (`l09_exit_ticket.py`)

```text
2
4
6
8
```

Fix: `range(2, 11, 2)` (or `range(2, 12, 2)`).
