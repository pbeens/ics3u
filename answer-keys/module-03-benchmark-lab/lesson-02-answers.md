# Module 3, Lesson 2 — Answers

**Lesson:** Counting and Adding · **Expectations:** A2.2, B3.2, C1.4

Teacher-only. Do not publish or link from the site.

## Review

1. 3, 4, 5, 6.
2. A reading of a clock that's always running; the number on its own is meaningless. Subtracting two readings gives the time between them.
3. `2`.

## Teach

### Counter (`l02_counter.py`)

```text
Multiples of 3 up to 20: 6
```

(3, 6, 9, 12, 15, 18.)

### Accumulator (`l02_accumulator.py`)

| `n` | `total` | Output |
|---|---|---|
| 1 | 1 | `1 1` |
| 2 | 3 | `2 3` |
| 3 | 6 | `3 6` |
| 4 | 10 | `4 10` |
| 5 | 15 | `5 15` |
| | | `Total: 15` |

## Predict, Then Step (`l02_shortcuts.py`)

`24`: 10 → 15 → 12 → 24.

## Investigate

### Loop against formula

Sample output (classroom computer):

```text
Loop:    500000500000 in 0.0346 s
Formula: 500000500000 in 0.000002 s
Same answer: True
```

1. `range(n)` gives 0 to n − 1; we need 1 to n.
2. `/` always gives a float: `500000500000.0`. `//` keeps an integer, so `total == formula_total` compares two integers. (Here they're still equal with `/`, because `n * (n + 1)` is always even, but the output shows `.0`.)
3. Three operations (`+`, `*`, `//`), whatever *n* is.

### Spot the problem

- **Program A** (`l02_mistake_reset.py`): `Total: 5`. `total = 0` is inside the loop, so it's reset every pass and only the last number survives. Move line 3 above the `for`.
- **Program B** (`l02_mistake_undefined.py`): `NameError: name 'total' is not defined`. Line 2 reads `total` before it has ever been given a value. Add `total = 0` before the loop.
- An accumulator starts **once, before the loop**: inside, it's reset every time; missing, it doesn't exist.

### Count and add together

```python
count = 0
total = 0
for n in range(2, 101, 2):
    count += 1
    total += n
print(count, total)
```

`50 2550`. (Or `range(1, 101)` with `if n % 2 == 0:`.)

## Modify

1. `range(1, 10, 2)`: `Total: 25`.
2. `count = 0` before the loop and `count += 1` inside: count is 5.
3. `print("Average:", total / count)`: `Average: 5.0`.

## Make

`loop_vs_formula.py`: three values of *n*, each timed both ways, in a table. Expected conclusion: the loop's time grows roughly in proportion to *n* (ten times the numbers, about ten times the time); the formula's time stays about the same (and may show as 0 or a tiny number).

## Exit Ticket (`l02_exit_ticket.py`)

`3 18` (n is 4, 6, 8).
