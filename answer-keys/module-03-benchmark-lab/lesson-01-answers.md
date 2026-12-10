# Module 3, Lesson 1 — Answers

**Lesson:** How Fast Is This Computer? · **Expectations:** A2.2, A3.1

Teacher-only. Do not publish or link from the site.

## Review

1. The number of cores (logical processors) the computer reports.
2. Nothing: `4 >= 8` is `False`, so the indented lines are skipped (an `else`, if there is one, runs instead).
3. Once for each item in the list `facts`.

## Teach

Times vary. Typical: about 0.01–0.02 s on a recent classroom computer, about 0.05–0.08 s in the browser. A second run is close but not identical: other programs and the operating system share the CPU.

## Predict, Then Step (`l01_range.py`)

1. Five times.
2. First `0`, last `4`.
3. ```text
   Lap 0
   Lap 1
   Lap 2
   Lap 3
   Lap 4
   Done
   ```

## Investigate

### Start, stop, and step (`l01_range_start_stop.py`)

```text
1 squared is 1
2 squared is 4
3 squared is 9
4 squared is 16
5 squared is 25
0
5
10
15
```

1. 1, 2, 3, 4, 5. `range()` stops *before* the stop value.
2. It's the step: count up by 5.
3. `range(10, 51, 10)` (any stop from 51 to 60 works).

### Spot the problem

- **Program A** (`l01_mistake_indent.py`): `IndentationError: expected an indented block after 'for' statement on line 2`. Nothing prints, not even `Counting...`, because Python checks the whole program's syntax before running any of it. Fix: indent line 3 by four spaces.
- **Program B** (`l01_mistake_range.py`): prints 0 to 4. Fix: `range(1, 6)`.
- A is a syntax error; B is a logic error.

### Ten million

About ten times as long (for example 0.013 s → 0.13 s). Not exactly ten times: small timings are noisy.

## Modify

1. `range(5_000_000)` and `"Counted to five million in ..."`.
2. `print(f"Counted to a million in {seconds * 1000:.0f} ms")`.
3. `print(f"{1_000_000 / seconds:,.0f} numbers per second")`: tens of millions per second on a classroom computer, fewer in the browser.

## Make

`benchmark.py` times `range(1_000_000)` and `range(10_000_000)` separately (two start/end pairs) and labels each. Three runs recorded in a comment. Look for a separate stopwatch for each test, not one around both.

## Exit Ticket (`l01_exit_ticket.py`)

```text
2
4
6
n is now 6
```

Students who include `8` haven't yet got where `range()` stops. The last line shows that the loop variable keeps its last value after the loop.
