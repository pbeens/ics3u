# Module 3, Lesson 5 — Answers

**Lesson:** Keep Going Until… · **Expectations:** A2.2, A4.1

Teacher-only. Do not publish or link from the site.

## Review

1. 4 times as long (0.08 ÷ 0.02).
2. Runs the lines in `try`; if one of them raises a `ValueError` (for example `int("lots")`), it jumps to the `except` block instead of crashing.
3. `n > 0 and n < 10` (or `0 < n < 10`).

## Teach

### Countdown (`l05_countdown.py`)

| `seconds` | `seconds > 0` | Output |
|---|---|---|
| 5 | True | `5` |
| 4 | True | `4` |
| 3 | True | `3` |
| 2 | True | `2` |
| 1 | True | `1` |
| 0 | False | `Go!` |

### Reverse benchmark

Varies: about 20–25 million in 2 seconds on a recent classroom computer (sample: `Counted to 24,271,121 in 2 seconds`), several million in the browser. This version also reads the clock on every pass, so it counts far fewer than `for` would in the same time.

## Predict, Then Step (`l05_doubling.py`)

1. 10 times.
2. `size_mb` is 1024, `steps` is 10. Output: `10 doublings to reach 1024 MB`.
3. `1 < 1` is `False`, so the loop never runs: `0 doublings to reach 1 MB`.

## Investigate

### Ask until it's right (`l05_ask_until_valid.py`, typing `lots`, `-3`, `8`)

```text
How many cores? lots
Please type a whole number, like 8.
How many cores? -3
Cores must be more than 0.
How many cores? 8
Thanks: 8 cores
```

1. So the condition `cores <= 0` is true the first time and the loop runs at least once.
2. `lots`: `int()` on line 4 raises `ValueError`, and lines 7–8 handle it. `-3`: lines 5–6.
3. Least: one question (a valid answer first time). Most: no limit.

### An infinite loop (`l05_mistake_infinite.py`)

1. `seconds` never changes, so `seconds > 0` is always true. Missing: `seconds = seconds - 1` inside the loop.
2. Thonny: Stop; IDLE and terminals: Ctrl+C.
3. `KeyboardInterrupt`, with a traceback showing the line that was running.

In the step-through box: `3` repeatedly, then the box stops with "Stopped after too many steps". `Go!` never prints.

### A loop that never runs (`l05_mistake_never_runs.py`)

1. `20 > 100` is `False` the first time, so the body never runs. Output: `Battery: 20`.
2. `while battery < 100:`. Output: `Charging: 30` up to `Charging: 100`, then `Battery: 100`. (The last `Charging` line is 100, not 90: the check happens before adding.)
3. A logic error.

## Modify

1. `seconds = 10`.
2. `seconds = seconds - 2`. From 5 it prints 5, 3, 1, then stops because −1 > 0 is false. With `while seconds != 0:` it would never stop: a good reason to use `>` in loop conditions.
3. For example:

   ```python
   start = 10
   seconds = start
   while seconds > 0:
       print(seconds)
       seconds = seconds - 1
   if start >= 10:
       print("Liftoff!")
   else:
       print("Go!")
   ```

## Make

See the Study Timer marking notes.

## Exit Ticket (`l05_exit_ticket.py`)

`81`. The loop runs 4 times: 1 → 3 → 9 → 27 → 81. (It checks 27 < 30, runs once more, and only then stops.)
